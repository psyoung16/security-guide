#!/usr/bin/env python3
"""의존성 검사 결과에서 '실제로 악용 중인 취약점'을 골라 우선순위를 매긴다.

입력 (파일 경로 또는 표준 입력, 형식은 자동 판별)
  - npm audit --json (pnpm·yarn의 같은 형식 포함)
  - pip-audit -f json
  - osv-scanner --format json
  - 취약점 ID 목록 (CVE-..., GHSA-..., PYSEC-... 를 인자로 직접)

하는 일
  1. 결과에서 패키지와 취약점 ID를 뽑는다
  2. OSV.dev API로 GHSA·PYSEC ID를 CVE로 바꾼다 (aliases)
  3. CISA KEV(실제 악용이 확인된 취약점 목록)와 대조한다
  4. 우선순위(최우선/높음/보통)를 매겨 마크다운 표로 출력한다

사용 예
  npm audit --json | python3 vuln_check.py -
  pip-audit -f json | python3 vuln_check.py -
  python3 vuln_check.py CVE-2025-55182 GHSA-2756-j7rr-9464

네트워크: api.osv.dev, www.cisa.gov(실패 시 raw.githubusercontent.com 미러)에 접속한다.
개인정보나 소스 코드는 보내지 않는다. 취약점 ID만 조회한다.
표준 라이브러리만 사용 (Python 3.9+).
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request

KEV_URLS = [
    "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
    "https://raw.githubusercontent.com/cisagov/kev-data/main/known_exploited_vulnerabilities.json",
]
OSV_URL = "https://api.osv.dev/v1/vulns/{}"
ID_RE = re.compile(r"\b(CVE-\d{4}-\d{4,}|GHSA(?:-[23456789cfghjmpqrvwx]{4}){3}|PYSEC-\d{4}-\d+|MAL-\d{4}-\d+)\b", re.I)
def norm_id(i):
    """OSV는 ID 대소문자를 구분한다: GHSA-xxxx-xxxx-xxxx 는 소문자, 나머지는 대문자."""
    i = i.strip()
    return "GHSA-" + i[5:].lower() if i.upper().startswith("GHSA-") else i.upper()


SEV_ORDER = {"critical": 4, "high": 3, "moderate": 2, "medium": 2, "low": 1}


def fetch_json(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "kr-security-guide-vuln-check/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def load_kev():
    last = None
    for url in KEV_URLS:
        try:
            d = fetch_json(url)
            return {v["cveID"].upper(): v for v in d["vulnerabilities"]}, d.get("catalogVersion", "?")
        except Exception as e:  # 다음 미러로
            last = e
    sys.exit(f"CISA KEV를 받을 수 없습니다: {last}")


def parse_input(data, coverage):
    """[(패키지, 버전 또는 범위, 심각도, [ID...], 고칠 방법)]"""
    rows = []
    if isinstance(data, dict) and "vulnerabilities" in data and isinstance(data["vulnerabilities"], dict):
        # npm audit (v7+)
        for name, v in data["vulnerabilities"].items():
            ids, direct = [], False
            for via in v.get("via", []):
                if isinstance(via, dict):
                    ids += ID_RE.findall(via.get("url", "") + " " + str(via.get("source", "")))
                    direct = True
            if not direct:
                continue  # 다른 패키지를 통해 걸린 항목은 원인 패키지 쪽에서 다룸
            fix = v.get("fixAvailable")
            fix_txt = "없음" if not fix else (f"{fix.get('name')}@{fix.get('version')}" + (" (주 버전 변경)" if fix.get("isSemVerMajor") else "")) if isinstance(fix, dict) else "npm audit fix"
            rows.append((name, v.get("range", ""), v.get("severity", ""), sorted(set(norm_id(i) for i in ids)), fix_txt))
    elif isinstance(data, dict) and "dependencies" in data:
        # pip-audit
        for dep in data["dependencies"]:
            if "skip_reason" in dep:
                coverage["skipped"].append({"package": dep["name"], "reason": dep["skip_reason"]})
                continue
            if not isinstance(dep.get("vulns"), list):
                sys.exit("pip-audit 결과에 취약점 목록이나 건너뛴 사유가 없습니다")
            coverage["checked"] += 1
            for vul in dep["vulns"]:
                ids = [vul["id"]] + vul.get("aliases", [])
                fix = ", ".join(vul.get("fix_versions", [])) or "없음"
                rows.append((dep["name"], dep.get("version", ""), "", sorted(set(norm_id(i) for i in ids)), fix))
    elif isinstance(data, dict) and "results" in data:
        # osv-scanner
        for res in data["results"]:
            for pkg in res.get("packages", []):
                p = pkg.get("package", {})
                for vul in pkg.get("vulnerabilities", []):
                    ids = [vul["id"]] + vul.get("aliases", [])
                    sev = (vul.get("database_specific") or {}).get("severity", "")
                    rows.append((p.get("name", ""), p.get("version", ""), sev.lower(), sorted(set(norm_id(i) for i in ids)), ""))
    else:
        sys.exit("입력 형식을 알 수 없습니다 (npm audit --json, pip-audit -f json, osv-scanner json, 또는 ID 목록)")
    return rows


def osv(i, cache):
    if i not in cache:
        try:
            cache[i] = fetch_json(OSV_URL.format(i), timeout=30)
        except urllib.error.HTTPError as exc:
            cache[i] = {} if exc.code == 404 else None
        except (OSError, ValueError):
            cache[i] = None
    return cache[i]


def resolve(ids, cache):
    """ID들의 별칭을 OSV로 넓혀 (CVE 목록, 심각도)를 구한다."""
    seen, queue, sev = set(), list(ids), ""
    cves = {i for i in ids if i.startswith("CVE-")}
    truncated = False
    failed = []
    while queue:
        i = norm_id(queue.pop(0))
        if i in seen:
            continue
        if len(seen) >= max(9, len(ids)):
            truncated = True
            break
        seen.add(i)
        rec = osv(i, cache)
        if rec is None:
            failed.append(i)
            continue
        sev = sev or str((rec.get("database_specific") or {}).get("severity", "")).lower()
        aliases = [norm_id(a) for a in rec.get("aliases", [])]
        cves.update(a for a in aliases if a.startswith("CVE-"))
        queue.extend(a for a in aliases if a not in seen)
    return sorted(cves), sev, failed, truncated


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="*", help="결과 파일 경로, '-'(표준 입력), 또는 취약점 ID")
    ap.add_argument("--json", action="store_true", help="JSON으로 출력")
    args = ap.parse_args()

    rows = []
    coverage = {"checked": 0, "skipped": []}
    direct_ids = [norm_id(a) for a in args.inputs if ID_RE.fullmatch(a)]
    files = [a for a in args.inputs if not ID_RE.fullmatch(a)]
    if direct_ids:
        rows += [("(직접 입력)", "", "", [i], "") for i in direct_ids]
    if not args.inputs or files:
        for f in files or ["-"]:
            text = sys.stdin.read() if f == "-" else open(f, encoding="utf-8").read()
            rows += parse_input(json.loads(text), coverage)

    kev, kev_ver = load_kev()
    cache, out = {}, []
    for pkg, ver, sev, ids, fix in rows:
        cves, osv_sev, failed, truncated = resolve(ids, cache)
        sev = sev or osv_sev
        hits = [kev[c] for c in cves if c in kev]
        malicious = any(i.startswith("MAL-") for i in ids)
        if hits:
            kev_status = "KEV 등재"
        elif failed:
            kev_status = "OSV 조회 실패 · KEV 대조 불완전"
        elif truncated:
            kev_status = "OSV 별칭 조회 한도 도달 · KEV 대조 불완전"
        elif not cves:
            kev_status = "대응 CVE 미확인"
        else:
            kev_status = "KEV 미등재"
        if hits or malicious:
            prio = "최우선"
            why = "실제 악용 중 (CISA KEV " + ", ".join(h["dateAdded"] for h in hits) + ")" if hits else "악성 패키지 (OSV MAL)"
            if any(h.get("knownRansomwareCampaignUse") == "Known" for h in hits):
                why += " · 랜섬웨어 사용"
        elif SEV_ORDER.get(sev, 0) >= 3:
            prio, why = "높음", f"심각도 {sev} · {kev_status}"
        elif failed or truncated or not cves:
            prio, why = "재확인", kev_status
        else:
            prio, why = "보통", f"심각도 {sev or '정보 없음'} · {kev_status}"
        out.append({"priority": prio, "package": pkg, "version": ver, "severity": sev, "ids": ids, "cves": cves,
                    "kev": [{"cve": h["cveID"], "dateAdded": h["dateAdded"], "dueDate": h.get("dueDate")} for h in hits],
                    "kevStatus": kev_status, "osvLookupFailures": failed, "aliasLimitReached": truncated, "reason": why, "fix": fix})

    rank = {"최우선": 0, "높음": 1, "재확인": 2, "보통": 3}
    out.sort(key=lambda r: (rank[r["priority"]], -SEV_ORDER.get(r["severity"], 0), r["package"]))
    if args.json:
        print(json.dumps({"kevCatalogVersion": kev_ver, "pipAuditCoverage": coverage, "results": out}, ensure_ascii=False, indent=2))
        return
    counts = {k: sum(1 for r in out if r["priority"] == k) for k in rank}
    print(f"CISA KEV 기준 버전 {kev_ver} · 취약점 {len(out)}건 — 최우선 {counts['최우선']} / 높음 {counts['높음']} / 재확인 {counts['재확인']} / 보통 {counts['보통']}\n")
    if coverage["checked"] or coverage["skipped"]:
        print(f"pip-audit 검사 완료 {coverage['checked']}개 · 건너뜀 {len(coverage['skipped'])}개")
        for dep in coverage["skipped"]:
            print(f"- 검사 건너뜀: {dep['package']} ({dep['reason']})")
    if not out:
        print("검사 범위 불완전 · 확인된 취약점 0건" if coverage["skipped"] else "발견된 취약점이 없습니다.")
        return
    print("| 우선순위 | 패키지 | 버전·범위 | ID | CVE | 판단 근거 | 고칠 방법 |")
    print("|---|---|---|---|---|---|---|")
    for r in out:
        print(f"| {r['priority']} | {r['package']} | {r['version']} | {', '.join(r['ids'])} | {', '.join(r['cves']) or '—'} | {r['reason']} | {r['fix'] or '—'} |")
    print("\n'최우선'은 즉시 조치. 감염된 악성 패키지였다면 설치한 시스템의 비밀값을 모두 교체한다 (references/vuln-lessons.md X12).")
    print("우선순위를 낮추려면 그 기능을 실제로 쓰지 않는다는 근거(코드 위치)를 남긴다 (references/vuln-sources.md §3).")


if __name__ == "__main__":
    main()
