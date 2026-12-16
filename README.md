# kr-security-guide · 대한민국 보안 개발 가이드

웹·API·AI 서비스를 만들 때 옆에 두고 보는 보안 체크리스트입니다. 개인정보 보호법·안전성 확보조치 기준 고시·AI 기본법과 OWASP(Top 10 2025, API Security 2023, LLM·Agentic Applications 2026, ASVS 5.0), 미국 NIST(SSDF, SP 800-63)·CISA(KEV)를 기준으로 개발 보안 항목을 [필수]/[권장]으로 정리했습니다.

사람이 읽는 문서이면서, **Claude·Codex·Gemini 등 여러 AI 코딩 도구에서 쓰는 스킬**로도 동작합니다. 스킬은 [Agent Skills 공개 표준](https://agentskills.io)(`SKILL.md`)을 따릅니다.

## 가이드의 의의와 한계

7년간 개발하면서 여러 프로젝트에서 놓친 부분을 다음 프로젝트에서는 확인할 수 있도록 이 가이드를 만들었습니다. 공식 가이드와 커뮤니티 도구를 참고해 제가 만드는 서비스에 필요한 점검 항목을 고르고, 리뷰에서 빠진 항목을 발견하면 핸드북에 반영합니다. 핸드북에서 AI 스킬도 함께 생성하므로 프로젝트나 코딩 도구가 바뀌어도 갱신한 기준을 그대로 쓸 수 있습니다.

예를 들어 파일 다운로드 기능을 만들 때 “로그인했는가?”와 “이 파일을 읽을 권한이 있는가?”를 각각 확인합니다. 다른 고객사의 테스트 계정으로 다운로드가 거부되는지 검사하고 그 테스트를 배포 절차에 넣으면, 이후 권한 검사가 빠진 변경도 배포 전에 발견할 수 있습니다.

**같은 점검 항목도 인프라에 따라 확인할 곳이 달라집니다.** 여러 고객사(테넌트)가 데이터베이스를 공유한다면 조회·내보내기에서 요청한 고객사의 데이터만 반환되는지 확인합니다. 고객사마다 별도 환경을 운영해도 백업 복원 도구를 함께 쓴다면, A사의 백업을 복원할 때 B사의 환경을 대상으로 선택할 수 없는지 따로 검증합니다.

점검 결과에는 확인한 코드·설정·테스트와 확인하지 못한 범위를 함께 기록합니다. 최종 검토자는 실제 운영 환경의 권한과 데이터 흐름을 대조하고 남은 위험을 검토해 배포 여부를 결정합니다. 법령 항목은 일반적인 안내이며 법률 자문이 아닙니다. 서비스에 적용되는 의무는 [국가법령정보센터의 현행 조문](https://www.law.go.kr/)에서 확인하세요.

온프레미스 설치, 폐쇄망, 테넌트 격리, 바이브코딩에 맞는 점검 예시는 [핸드북 §2](skills/kr-security-guide/references/02-threat-modeling.md)에 있습니다.

**기준의 역할:** 법적 의무는 국내 법령과 개인정보보호위원회 안내를 따릅니다. 취약점 데이터와 개발 보안 표준은 미국(NIST·CISA)과 OWASP가 가장 체계적으로 공개·갱신하고 있어 기술 판단의 근거로 씁니다. 둘이 다르면 국내 법령이 우선합니다. 출처별 갱신 상태는 `references/vuln-sources.md`와 핸드북 §19.1에 적어 둡니다.

## 구성

```
security-guide/
├── security-handbook-v1.11.md        ← 원본 (사람이 읽고 편집하는 유일한 파일)
├── skills/kr-security-guide/        ← 표준 스킬 (모든 도구 공통)
│   ├── SKILL.md                     ← 작업 절차 + 섹션 지도
│   ├── references/                  ← 섹션별 분할본, 법령 역색인 (자동 생성)
│   │                                  + kr-ai-law.md, vuln-sources.md, vuln-lessons.md (직접 작성)
│   ├── scripts/vuln_check.py        ← 의존성 검사 결과 → 실제 악용(CISA KEV) 여부·우선순위
│   └── templates/audit-report.md    ← 배포 전 점검 결과 양식
├── adapters/AGENTS.snippet.md       ← 스킬 미지원 도구용 안내 블록
├── scripts/
│   ├── split.py                     ← 원본 → references/ 생성
│   ├── validate.py                  ← 구조·표준 검사
│   └── install.sh                   ← 도구별 스킬 폴더에 링크 설치
├── .claude-plugin/                  ← (선택) Claude Code 플러그인 설치용
├── MAINTENANCE.md                   ← 월간 갱신 절차와 주의사항 (교차 검증)
└── AGENTS.md                        ← 이 저장소를 편집하는 에이전트용 규칙
```

AI 도구는 평소에 `SKILL.md`의 이름과 설명만 보고 있다가, 보안 작업일 때만 필요한 섹션 파일을 골라 읽습니다. 80KB 핸드북을 매번 통째로 읽지 않습니다.

## 할 수 있는 일

| 작업 | 예시 요청 |
|---|---|
| 개발 중 확인 | "이미지 업로드 기능 만들어 줘" → §12·§8 기준으로 구현 |
| 배포 전 점검 | "배포 전에 보안 점검해 줘" → §17 체크리스트를 코드에 대입해 결과표 작성 |
| 취약점 동향 | "우리 의존성에 지금 악용되는 취약점 있어?" → 의존성 검사 + CISA KEV 대조 + 최근 사고 지양 목록 |
| 사고 대응 | "고객 정보가 유출된 것 같아" → 확인·차단·통지·신고 순서와 국내 기준 |
| 법령 질문 | "이 기능이 개인정보 보호법 몇 조에 걸려?", "챗봇 넣으면 AI 기본법상 뭘 해야 해?" |

## 설치

### Claude Code · Codex CLI · Gemini CLI (스킬 지원 도구)

```bash
sh scripts/install.sh --dry-run   # 할 일만 확인
sh scripts/install.sh             # ~/.claude, ~/.codex, ~/.gemini 중 있는 곳에 설치
```

`~/.<도구>/skills/kr-security-guide`에 이 저장소를 가리키는 심볼릭 링크를 만듭니다. 원본이 한 곳이라 수정하면 모든 도구에 바로 반영됩니다. 제거는 `sh scripts/install.sh --uninstall`입니다.

도구별 스킬 폴더 위치는 버전에 따라 바뀔 수 있으니 각 도구 문서를 확인하세요.

### Claude Code 플러그인으로 (GitHub에 올린 뒤)

```
/plugin marketplace add {GitHub 사용자명}/security-guide
/plugin install kr-security-guide@kr-security-guide
```

### 스킬을 지원하지 않는 도구 (Cursor, Copilot 등)

`adapters/AGENTS.snippet.md` 내용을 프로젝트의 `AGENTS.md`(또는 도구별 규칙 파일)에 붙이고 경로를 바꿉니다.

### ChatGPT · Gemini 웹 채팅

GPTs나 Gems를 만들고 `SKILL.md`를 지침으로, `references/` 파일을 지식 파일로 올립니다.

## 취약점 확인 (스킬 없이 직접)

```bash
npm audit --json > audit.json
python3 skills/kr-security-guide/scripts/vuln_check.py audit.json
```

`pip-audit -f json`, `osv-scanner --format json` 결과나 CVE·GHSA 번호도 넣을 수 있습니다. 취약점 ID만 OSV.dev와 CISA에 조회하며 코드나 개인정보는 보내지 않습니다.

## 공식 가이드와 법령 원문

설계·구현 단계에서 적용할 항목은 이 가이드로 고르고, 배포 전에는 [§17 체크리스트](skills/kr-security-guide/references/17-predeploy-checklist.md)로 검증 결과를 정리하세요. 세부 기준과 법적 의무는 다음 원문에서 확인할 수 있습니다.

- 개발 단계별 보안 활동과 보안약점별 대응 방법은 [KISA 소프트웨어 개발보안 가이드](https://www.kisa.or.kr/2060204/form?lang_type=KO&page=&postSeq=5)를 참고하세요.
- 개인정보 처리 의무는 국가법령정보센터의 [개인정보 보호법](https://www.law.go.kr/법령/개인정보보호법)과 [시행령](https://www.law.go.kr/법령/개인정보보호법시행령)에서 확인하세요. 처리방침 작성 예시는 개인정보보호위원회의 [개인정보 처리방침 표준(안)](https://www.privacy.go.kr/front/bbs/bbsView.do?bbsNo=BBSMSTR_000000000049&bbscttNo=20869)을 참고하세요.

## 커뮤니티 참고 저장소

다음은 외부 개발자와 팀이 공개한 도구입니다. 각 기준을 프로젝트에 적용하는 예시로 활용하세요.

- **온프레미스 인프라 점검**에 KISA 가이드를 활용하는 예시 · [KESE-KIT](https://github.com/cdppcorp/KESE-KIT)
- **서비스별 개인정보 처리방침·이용약관 초안** 작성 · [korean-privacy-terms](https://github.com/kimlawtech/korean-privacy-terms)
- **AI 작성 코드의 1차 검사와 폐쇄망 취약점 데이터 반입** · [vibecode-checker](https://github.com/Lex6won/vibecode-checker)

## 내용 고치기

**1개월마다 갱신합니다.** 절차와 주의사항(특히 **교차 검증**)은 [MAINTENANCE.md](MAINTENANCE.md)에 있습니다.

```bash
# 1. security-handbook-v*.md 를 고친다 (버전을 올리면 파일 이름도 바꾼다)
python3 scripts/split.py      # 2. 참고 파일 다시 생성
python3 scripts/validate.py   # 3. 검사
```

`references/kr-ai-law.md`(국내 AI 법령·가이드, 바이브코딩)는 직접 작성한 파일이라 split.py가 건드리지 않습니다.
