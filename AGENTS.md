# 이 저장소에서 작업하는 AI 에이전트를 위한 규칙

이 저장소는 대한민국 서비스용 보안 개발 가이드와, 그것을 AI 도구에서 쓰는 표준 스킬(`skills/kr-security-guide/`)을 담고 있다.

## 편집 규칙
- **원본은 `security-handbook-v*.md` 하나다.** 내용을 바꿀 때는 이 파일만 고친다.
- `skills/kr-security-guide/references/`의 `NN-*.md`와 `law-kr-index.md`, `SKILL.md`의 섹션 지도 블록은 **자동 생성**된다. 직접 고치지 말고 원본을 고친 뒤 `python3 scripts/split.py`를 실행한다.
- 직접 쓰는 파일: `SKILL.md`(섹션 지도 블록 제외), `references/kr-ai-law.md`, `references/vuln-sources.md`, `references/vuln-lessons.md`, `scripts/`(스킬 안), `templates/`, `adapters/`.
- 핸드북 섹션을 추가하면 `scripts/split.py`의 `SLUGS`와 `WHEN`에 항목을 추가한다.
- 변경 후 `python3 scripts/validate.py`가 통과해야 한다.
- **갱신(월 1회)과 새 사실 추가는 `MAINTENANCE.md`를 따른다. 교차 검증 없이 넣지 않는다.** 기억으로 번호·날짜·조문을 채우지 않고, 이번에 조회한 출처를 근거 줄에 남긴다.

## 표준 준수
- `SKILL.md`는 Agent Skills 공개 표준만 쓴다: frontmatter는 `name`, `description`만. 특정 도구 전용 필드나 도구 이름(Read, Bash 등)을 본문에 쓰지 않는다.
- 스크립트는 Python 표준 라이브러리(3.9+)와 POSIX 셸만 쓴다.

## 이 가이드를 다른 프로젝트에서 쓰려면
`README.md`의 설치 방법을 따른다. 스킬을 지원하지 않는 도구는 `adapters/AGENTS.snippet.md`를 그 프로젝트의 `AGENTS.md`에 붙인다.
