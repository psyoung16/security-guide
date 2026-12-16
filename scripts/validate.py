#!/usr/bin/env python3
"""스킬 구조 검사 (CI·커밋 전용). 표준 라이브러리만 사용.

검사 항목
- SKILL.md frontmatter: name·description만, name 형식(소문자·숫자·하이픈, 64자 이하)과 폴더 이름 일치, description 1024자 이하
- SKILL.md 본문 500줄 이하 (필요한 것만 읽게 하는 구조 유지)
- SKILL.md·AGENTS.md·references에서 언급한 references/·templates/ 파일이 실제로 있는지
- 자동 생성 파일이 원본과 일치하는지 (split.py --check)
- 머리말 "기준:" 줄의 표준 버전과 §19.1 기준 표준 버전 표가 일치하는지
- 검토 주기 1개월: 머리말 검토일→다음 정기 검토, §19.1 확인일→다음 확인, 참고 파일의 확인일→다음 확인이 31일 이내인지
- 직접 쓰는 참고 파일(kr-ai-law, vuln-sources, vuln-lessons)에 "다음 확인" 날짜가 있는지
- 사례집: 사례마다 교차 검증 등급([공식]/[2차]/[단일 출처])과 "근거" 줄이 있는지
- (경고) 날짜가 지난 항목, [단일 출처] 사례. --strict면 경고도 실패로 처리

사용법: python3 scripts/validate.py [--strict] [--today YYYY-MM-DD]
"""
import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "kr-security-guide"
errors = []
warnings = []

ap = argparse.ArgumentParser()
ap.add_argument("--strict", action="store_true", help="검토일 경과 경고도 실패로 처리")
ap.add_argument("--today", help="기준 날짜 (테스트용, 기본은 오늘)")
args = ap.parse_args()
today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()

text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
if not m:
    errors.append("SKILL.md: frontmatter가 없습니다")
else:
    fields = dict(re.findall(r"^([a-z_-]+):\s*(.*)$", m.group(1), re.M))
    extra = set(fields) - {"name", "description"}
    if extra:
        errors.append(f"SKILL.md: 표준 외 frontmatter 필드 {sorted(extra)} (범용성을 위해 name, description만)")
    name = fields.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"SKILL.md: name 형식 오류 '{name}'")
    if name != SKILL.name:
        errors.append(f"SKILL.md: name '{name}'이 폴더 이름 '{SKILL.name}'과 다릅니다")
    desc = fields.get("description", "")
    if not desc or len(desc) > 1024:
        errors.append(f"SKILL.md: description 길이 {len(desc)}자 (1~1024)")

lines = text.count("\n")
if lines > 500:
    errors.append(f"SKILL.md: {lines}줄 (500줄 이하 권장)")

for f in [SKILL / "SKILL.md", ROOT / "AGENTS.md", ROOT / "adapters" / "AGENTS.snippet.md", *SKILL.glob("references/*.md")]:
    for ref in set(re.findall(r"`?((?:references|templates)/[\w.-]+\.md|scripts/vuln_check\.py)`?", f.read_text(encoding="utf-8"))):
        if not (SKILL / ref).exists():
            errors.append(f"{f.relative_to(ROOT)}: 없는 파일 언급 {ref}")

r = subprocess.run([sys.executable, str(ROOT / "scripts" / "split.py"), "--check"], capture_output=True, text=True)
if r.returncode != 0:
    errors.append("자동 생성 파일이 최신이 아닙니다 → python3 scripts/split.py\n" + r.stdout + r.stderr)

# ── 표준 버전 일치와 검토일 ─────────────────────
handbooks = sorted(ROOT.glob("security-handbook-v*.md"), key=lambda p: [int(x) for x in re.findall(r"\d+", p.stem)])
hb_text = handbooks[-1].read_text(encoding="utf-8")
MAX_CYCLE = 31  # 검토 주기 1개월
D = datetime.date.fromisoformat


def check_cycle(label, checked, due):
    if (D(due) - D(checked)).days > MAX_CYCLE:
        errors.append(f"{label}: 확인일 {checked} → 다음 확인 {due} 간격이 {MAX_CYCLE}일을 넘습니다 (검토 주기 1개월)")
    if D(due) < today:
        warnings.append(f"{label}: 다음 확인일 {due} 지남")


m = re.search(r"v[\d.]+ · (\d{4}-\d{2}-\d{2}) 검토 .*?다음 정기 검토 (\d{4}-\d{2}-\d{2})", hb_text)
if not m:
    errors.append(f"{handbooks[-1].name}: 머리말에 'vX · YYYY-MM-DD 검토 … 다음 정기 검토 YYYY-MM-DD'가 없습니다")
else:
    check_cycle("핸드북 정기 검토", m.group(1), m.group(2))

for name in ["kr-ai-law.md", "vuln-sources.md", "vuln-lessons.md"]:
    t = (SKILL / "references" / name).read_text(encoding="utf-8")
    mm = re.search(r"(?:확인일|조사일): (\d{4}-\d{2}-\d{2}) · 다음 확인: (\d{4}-\d{2}-\d{2})", t)
    if not mm:
        errors.append(f"references/{name}: 머리에 '확인일: YYYY-MM-DD · 다음 확인: YYYY-MM-DD'가 없습니다")
    else:
        check_cycle(f"references/{name}", mm.group(1), mm.group(2))

lessons = (SKILL / "references" / "vuln-lessons.md").read_text(encoding="utf-8")
cases = re.split(r"\n(?=### )", lessons)[1:]
for c in cases:
    title = c.splitlines()[0]
    tag = re.search(r"\[(공식|2차|단일 출처)\]", title)
    if not tag:
        errors.append(f"vuln-lessons.md '{title[4:40]}…': 교차 검증 등급([공식]/[2차]/[단일 출처])이 없습니다")
    elif tag.group(1) == "단일 출처":
        warnings.append(f"vuln-lessons.md '{title[4:40]}…': [단일 출처] — 교차 검증 필요")
    if "**근거:**" not in c:
        errors.append(f"vuln-lessons.md '{title[4:40]}…': '근거' 줄이 없습니다")

basis = re.search(r"^- 기준: (.*)$", hb_text, re.M)
declared = dict(re.findall(r"([^,]+?) \(([^)]+)\)", basis.group(1))) if basis else {}
declared = {k.strip(): v for k, v in declared.items()}
sec = re.search(r"### 19\.1 .*?\n(\|.*?)(?:\n\n|\Z)", hb_text, re.S)
if not sec:
    errors.append("핸드북에 '### 19.1 기준 표준 버전' 표가 없습니다")
else:
    rows = [[c.strip() for c in r.strip("|").split("|")] for r in sec.group(1).splitlines()[2:]]
    for row in rows:
        name, ver, due = row[0], row[1], row[-1]
        if name in declared and declared[name] != ver:
            errors.append(f"버전 불일치: 머리말 '{name} ({declared[name]})' ↔ §19.1 '{ver}'")
        if name.startswith("OWASP") and name not in declared:
            errors.append(f"§19.1의 '{name}'이 머리말 '기준:' 줄에 없습니다")
        checked = row[-2]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", due) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked):
            check_cycle(f"§19.1 {name} ({ver})", checked, due)
    for name in declared:
        if name.startswith("OWASP") and name not in [r[0] for r in rows]:
            errors.append(f"머리말 '기준:'의 '{name}'이 §19.1 표에 없습니다")

size = sum(p.stat().st_size for p in SKILL.rglob("*.md"))
largest = max(SKILL.glob("references/*.md"), key=lambda p: p.stat().st_size)
for w in warnings:
    print("경고:", w)
if errors or (args.strict and warnings):
    print("검사 실패:")
    for e in errors + (warnings if args.strict else []):
        print(" -", e)
    sys.exit(1)
print(f"검사 통과: SKILL.md {lines}줄, 스킬 전체 {size // 1024}KB, 가장 큰 참고 파일 {largest.name} ({largest.stat().st_size // 1024}KB)")
