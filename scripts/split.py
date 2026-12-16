#!/usr/bin/env python3
"""핸드북(원본) → 스킬 참고 파일 생성.

원본은 저장소 루트의 security-handbook-v*.md 한 파일이고, 사람은 그 파일만 편집한다.
이 스크립트가 만드는 것:
  skills/kr-security-guide/references/00-overview.md ~ 19-*.md   섹션별 분할본
  skills/kr-security-guide/references/law-kr-index.md            법령 조문 → 체크 항목 역색인
  skills/kr-security-guide/SKILL.md 안의 <!-- sections:start/end --> 블록 (섹션 지도)

사람이 직접 쓴 참고 파일(예: kr-ai-law.md)은 건드리지 않는다.

사용법:
  python3 scripts/split.py            # 생성
  python3 scripts/split.py --check    # 생성 결과가 최신인지 확인만 (CI용, 다르면 종료 코드 1)
표준 라이브러리만 사용 (Python 3.9+).
"""
import argparse
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "kr-security-guide"
REF = SKILL / "references"

# 섹션 번호 → 파일 이름 (영문 슬러그). 핸드북에 섹션이 늘면 여기에 추가한다.
SLUGS = {
    1: "principles", 2: "threat-modeling", 3: "input-injection", 4: "authentication",
    5: "session-token", 6: "access-control", 7: "secrets", 8: "privacy-kr",
    9: "cryptography", 10: "browser-security", 11: "api", 12: "file-upload",
    13: "errors-logging", 14: "supply-chain", 15: "infra-deploy", 16: "ai-automation",
    17: "predeploy-checklist", 18: "incident-response-kr", 19: "standards-owasp-web-api",
    20: "references",
}
# 섹션 지도에 붙이는 "언제 읽나" 안내
WHEN = {
    1: "판단이 애매할 때 원칙 확인",
    2: "새 기능 설계 전",
    3: "폼·API 입력, DB 쿼리, 외부 URL 요청, 셸 명령",
    4: "로그인, 비밀번호, 소셜 로그인, 2단계 인증",
    5: "쿠키, 세션, JWT, 토큰 저장",
    6: "남의 데이터 접근 차단(IDOR), 관리자 기능, 권한",
    7: "API 키, .env, 비밀값 유출",
    8: "개인정보 수집·저장·마스킹·외부 전송·파기 (국내법)",
    9: "해시, 암호화, 랜덤 토큰",
    10: "보안 헤더, CSP, CORS, CSRF",
    11: "API 설계, 레이트 리밋, 웹훅",
    12: "파일·이미지 업로드",
    13: "오류 메시지, 로그, 알림",
    14: "패키지 추가, 취약점 검사, CI",
    15: "배포, 프록시·CDN(Cloudflare), 서버 설정",
    16: "봇·AI 크롤러, 서비스 속 LLM·RAG, 코딩 에이전트·MCP, OWASP LLM/에이전트 2026",
    17: "배포 전 점검 (전체 확인표)",
    18: "보안 사고·개인정보 유출 대응과 신고 (국내 기준)",
    19: "기준 표준 버전·다음 확인일, OWASP 웹 2025·API 2023 위험별 검증표",
    20: "출처 링크",
}

SECTION_RE = re.compile(r"^## (\d+)\.\s+(.*)$")
ARTICLE_RE = re.compile(r"제\s?([\d·~]+)조((?:의\d+)?)")
LINK_RE = re.compile(r"\[([^\]]+)\]\((https://www\.law\.go\.kr/[^)]+)\)")


def find_handbook():
    files = sorted(ROOT.glob("security-handbook-v*.md"),
                   key=lambda p: [int(x) for x in re.findall(r"\d+", p.stem)])
    if not files:
        sys.exit("security-handbook-v*.md 파일을 찾을 수 없습니다")
    return files[-1]


def parse(text):
    """(머리말 줄들, [(번호, 제목, 줄들)])"""
    lines = text.split("\n")
    pre, sections, cur = [], [], None
    for line in lines:
        m = SECTION_RE.match(line)
        if m:
            cur = (int(m.group(1)), m.group(2).strip(), [line])
            sections.append(cur)
        elif cur:
            cur[2].append(line)
        else:
            pre.append(line)
    # 머리말에서 목차는 뺀다 (섹션 지도가 대신함)
    out, skip = [], False
    for line in pre:
        if line.startswith("## 목차"):
            skip = True
            continue
        if skip and line.strip() == "---":
            skip = False
            continue
        if not skip:
            out.append(line)
    # 섹션 끝의 구분선 정리
    cleaned = []
    for n, title, body in sections:
        while body and body[-1].strip() in ("", "---"):
            body.pop()
        cleaned.append((n, title, body))
    return out, cleaned


def law_name(url):
    return urllib.parse.unquote(url.rstrip("/").split("/")[-1])


def expand(nums, suffix):
    out = []
    parts = nums.split("·")
    for i, p in enumerate(parts):
        if "~" in p:
            a, b = p.split("~")
            if a.isdigit() and b.isdigit():
                out += [str(x) for x in range(int(a), int(b) + 1)]
            continue
        if p.isdigit():
            out.append(p + (suffix if i == len(parts) - 1 else ""))
    return out


def plain(s, n=90):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\*\*판단 근거\*\*.*", "", s)
    s = re.sub(r"[*`]", "", s).replace("- [ ]", "")
    s = re.sub(r"\[(필수|권장)\]", "", s).strip(" -·")
    s = s.replace("|", "/")
    return s if len(s) <= n else s[: n - 1] + "…"


def build_law_index(sections, version_label):
    rows = {}  # (법령, 조문) -> [(섹션, 등급, 요약)]
    for n, title, body in sections:
        item, item_links = None, []
        for line in body:
            stripped = line.strip()
            if stripped.startswith("- [ ]"):
                item = stripped
            elif not stripped.startswith("**판단 근거**"):
                item = stripped  # 체크 항목이 아닌 줄(목록·문단)은 그 줄 자체가 항목
            links = [law_name(u) for _, u in LINK_RE.findall(line)]
            for m in ARTICLE_RE.finditer(line):
                before = line[max(0, m.start() - 6): m.start()]
                if "고시" in before:
                    law = "개인정보의안전성확보조치기준"
                elif "시행령" in before:
                    law = "개인정보보호법시행령"
                elif len(set(links)) == 1:
                    law = links[0]
                elif "개인정보보호법" in links or n in (8, 18):
                    law = "개인정보보호법"
                else:
                    law = "기타"
                grade = "필수" if "[필수]" in (item or "") else "권장" if "[권장]" in (item or "") else "—"
                for art in expand(m.group(1), m.group(2)):
                    rows.setdefault((law, art), [])
                    entry = (f"§{n}", grade, plain(item or line))
                    if entry not in rows[(law, art)]:
                        rows[(law, art)].append(entry)

    def art_key(a):
        m = re.match(r"(\d+)(?:의(\d+))?", a)
        return (int(m.group(1)), int(m.group(2) or 0))

    names = {"개인정보보호법": "개인정보 보호법", "개인정보보호법시행령": "개인정보 보호법 시행령",
             "개인정보의안전성확보조치기준": "개인정보의 안전성 확보조치 기준 (고시)"}
    out = [
        "# 국내 법령 조문 → 체크 항목 역색인",
        "",
        f"> 자동 생성 파일 (`scripts/split.py`). 직접 고치지 말고 핸드북 원본을 고친 뒤 다시 생성한다. 기준: {version_label}",
        "",
        "\"이 기능이 몇 조에 걸리나\", \"제N조 관련해서 뭘 해야 하나\"에 답할 때 이 표에서 해당 섹션을 찾은 뒤 그 섹션 파일을 읽는다.",
        "조문 해석은 기준일 이후 바뀌었을 수 있다. 법적 판단을 말할 때는 국가법령정보센터(law.go.kr)의 현행 조문을 확인한다.",
        "",
    ]
    for law in sorted({k[0] for k in rows}, key=lambda x: list(names).index(x) if x in names else 99):
        out += [f"## {names.get(law, law)}", "", "| 조문 | 섹션 | 등급 | 항목 |", "|---|---|---|---|"]
        for (lw, art) in sorted([k for k in rows if k[0] == law], key=lambda k: art_key(k[1])):
            for sec, grade, text in rows[(lw, art)]:
                base, _, sub = art.partition("의")
                label = f"제{base}조" + (f"의{sub}" if sub else "")
                out.append(f"| {label} | {sec} | {grade} | {text} |")
        out.append("")
    return "\n".join(out), len(rows)


def build(check=False):
    hb = find_handbook()
    text = hb.read_text(encoding="utf-8")
    m = re.search(r"^v([\d.]+) · ([\d-]+) 검토", text, re.M)
    version_label = f"{hb.name} (v{m.group(1)}, {m.group(2)} 검토)" if m else hb.name
    pre, sections = parse(text)

    files = {}
    head = lambda n: f"> 원본: `{hb.name}` §{n} · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것\n\n"
    files["00-overview.md"] = f"> 원본: `{hb.name}` 머리말 · 자동 생성 (`scripts/split.py`)\n\n" + "\n".join(pre).strip() + "\n"
    table = ["| 섹션 | 파일 | 언제 읽나 | 체크 항목 |", "|---|---|---|---|"]
    for n, title, body in sections:
        name = f"{n:02d}-{SLUGS.get(n, f'section-{n}')}.md"
        files[name] = head(n) + "\n".join(body).strip() + "\n"
        items = sum(1 for l in body if l.strip().startswith("- [ ]"))
        table.append(f"| §{n} {title} | `references/{name}` | {WHEN.get(n, '')} | {items or '—'} |")
    law_md, law_count = build_law_index(sections, version_label)
    files["law-kr-index.md"] = law_md

    skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    block = "<!-- sections:start (scripts/split.py가 갱신) -->\n" + f"기준 원본: {version_label}\n\n" + "\n".join(table) + "\n<!-- sections:end -->"
    starts = list(re.finditer(r"^<!-- sections:start[^\n]*-->$", skill_md, re.M))
    ends = list(re.finditer(r"^<!-- sections:end -->$", skill_md, re.M))
    if len(starts) != 1 or len(ends) != 1 or starts[0].end() > ends[0].start():
        sys.exit("SKILL.md: 섹션 지도 시작·끝 표식이 순서대로 한 쌍 있어야 합니다")
    new_skill = skill_md[:starts[0].start()] + block + skill_md[ends[0].end():]

    stale = []
    for name, content in files.items():
        p = REF / name
        if not p.exists() or p.read_text(encoding="utf-8") != content:
            stale.append(str(p.relative_to(ROOT)))
    if new_skill != skill_md:
        stale.append("skills/kr-security-guide/SKILL.md (섹션 지도)")
    # 사라진 섹션의 옛 파일
    generated = re.compile(r"^\d{2}-.*\.md$")
    leftovers = [p for p in REF.glob("*.md") if generated.match(p.name) and p.name not in files]

    if check:
        if stale or leftovers:
            print("최신이 아님:", *stale, *[str(p) for p in leftovers], sep="\n  ")
            return 1
        print("참고 파일이 최신입니다")
        return 0

    REF.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (REF / name).write_text(content, encoding="utf-8")
    for p in leftovers:
        p.unlink()
    (SKILL / "SKILL.md").write_text(new_skill, encoding="utf-8")
    total = sum(1 for n, t, b in sections for l in b if l.strip().startswith("- [ ]"))
    print(f"원본: {hb.name}")
    print(f"섹션 {len(sections)}개 + 머리말 → references/ ({len(files) - 1}개 파일), 체크 항목 {total}개")
    print(f"법령 역색인: 조문 {law_count}개")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="생성하지 않고 최신 여부만 확인")
    sys.exit(build(check=ap.parse_args().check))
