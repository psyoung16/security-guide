---
name: kr-security-guide
description: 대한민국 서비스용 웹·API·AI 보안 개발 가이드. 개인정보 보호법·안전성 확보조치 기준 고시·AI 기본법과 OWASP(Top 10 2025, API 2023, LLM·에이전트 2026, ASVS 5.0)를 기준으로 개발 보안 항목을 [필수]/[권장]으로 정리했다. 로그인·업로드·결제·개인정보·AI 기능을 만들거나 리뷰할 때, 배포 전 보안 점검을 할 때, 프로젝트 의존성에 최근 취약점·공급망 공격이 있는지 확인할 때, 개인정보 유출·보안 사고 대응과 신고 기준을 판단할 때, AI 코딩 에이전트 사용 시 위험을 점검할 때 쓴다. Use for secure coding, security review, pre-deploy security audit, dependency vulnerability triage (CISA KEV), Korean privacy law (PIPA) and AI Basic Act compliance, and incident response in Korea.
---

# 대한민국 보안 개발 가이드

웹·API·AI 서비스를 만들 때 지켜야 할 보안 항목과 국내 법령 요건을 담은 가이드다. 이 파일은 목차와 작업 절차만 담고 있고, 본문은 `references/` 아래 섹션별 파일에 있다.

## 읽는 법

- **필요한 섹션 파일만 읽는다.** 전체를 한꺼번에 읽지 않는다. 아래 섹션 지도에서 작업과 맞는 파일을 1~3개 고른다.
- 설치 환경이나 개발 방식이 점검 범위에 영향을 주면 `references/02-threat-modeling.md`에서 온프레미스·외부 통신 제한·테넌트 격리·바이브코딩 중 해당하는 조건을 함께 확인한다.
- 항목 등급: **[필수]** 해당 기능이 있으면 배포 전에 충족해야 함 / **[권장]** 생략하면 사유를 남김. 등급과 판단 근거는 `references/00-overview.md`에 정의돼 있다.
- 법령 조문에서 출발하는 질문은 `references/law-kr-index.md`(조문 → 항목 역색인)부터 본다.
- AI 기본법, 생성형 AI 개인정보 처리, 국내 AI 보안 가이드, AI 코딩(바이브코딩) 관련 질문은 `references/kr-ai-law.md`를 본다.

## 작업 모드

### 1. 개발 중 (기능 구현·코드 리뷰)
1. 만드는 기능에 해당하는 섹션을 섹션 지도에서 고른다. 예: 로그인 → §4·§5, 이미지 업로드 → §12·§8, AI 챗봇 → §16·§8.
2. 그 섹션의 [필수] 항목을 먼저 코드에 반영하거나, 빠진 점을 지적한다.
3. 지적할 때는 항목 번호(§N)와 이유를 함께 말한다. 코드로 확인하지 못한 것은 "확인 못 함"으로 구분한다.

### 2. 배포 전 점검 (저장소 전체 감사)
1. `references/17-predeploy-checklist.md`의 확인표를 기준으로 삼는다. 항목마다 관련 섹션 파일에서 세부 기준을 확인한다. OWASP 위험별로 정리해야 하면 `references/19-standards-owasp-web-api.md`(웹·API)와 `references/16-ai-automation.md` §16.7(LLM·에이전트)의 합격 기준을 쓴다.
2. 각 항목을 **실제 코드·설정에서 근거를 찾아** 판정한다. 추측으로 ✅를 주지 않는다. 가능하면 실행해서 확인한다(헤더 응답, 권한 우회 요청 등).
3. 결과는 `templates/audit-report.md` 양식으로 작성한다: ✅ 적용 / ⚠️ 부분 / ❌ 미적용 / ➖ 해당 없음(사유 필수), 항목별 근거(파일:줄 또는 실험 결과), 배포 전 반드시 고칠 것 우선순위.
4. 해당 없음과 예외는 조건과 사유를 남긴다 (`00-overview.md` 규칙).

### 3. 사고 대응 (유출·침해 발생)
1. `references/18-incident-response-kr.md`에 따라 인지 시각을 기록하고, 증거 보존·피해 차단과 동시에 통지·신고 판단을 시작한다. 복구와 회고는 진행 상황에 맞춰 수행한다.
2. 정보주체에 대한 가능성 통지, 유출등 사실 통지, 기관 신고의 요건과 기산점을 각각 확인한다.
3. 신고 기준·기한은 반드시 현행 시행령과 개인정보보호위원회 안내로 다시 확인하라고 함께 말한다.

### 4. 취약점 동향 확인 (의존성·최근 사고)
1. `references/vuln-sources.md`의 확인 순서를 따른다: 언어별 의존성 검사 → `scripts/vuln_check.py`로 실제 악용(CISA KEV) 여부와 우선순위 표시 → KISA 보호나라 보안공지 → 프레임워크·AI 도구 공식 공지.
2. KEV에 있거나 악성 패키지면 **최우선**으로 알리고, 감염 버전이었다면 설치한 시스템의 비밀값 교체까지 안내한다.
3. "그 기능을 안 쓰니 괜찮다"고 우선순위를 낮출 때는 코드 근거를 함께 제시한다.
4. 코드 리뷰·점검 중에는 `references/vuln-lessons.md` §0의 지양 목록(X1~)에 해당하는 습관이 있는지도 확인하고, 해당하면 사례 번호와 함께 지적한다.
5. 사례집의 [2차]·[단일 출처] 내용을 인용할 때는 그 등급을 밝힌다.
6. 개발자가 "왜 그렇게까지 해야 하나"고 물으면 강요하지 말고 `references/vuln-lessons.md` §5 표로 근거 사례와 최소·권장·강화 선택지, 각 비용을 보여주고 고르게 한다.

### 5. 법령 질문
1. `references/law-kr-index.md` 또는 `references/kr-ai-law.md`에서 관련 항목을 찾고, 해당 섹션을 읽은 뒤 답한다.
2. 이 가이드의 기준일 이후 법령이 바뀌었을 수 있다. 확정적으로 말하기 전에 국가법령정보센터(law.go.kr)에서 현행 조문을 확인한다. 확인할 수 없는 환경이면 "기준일 시점 내용"이라고 밝힌다.
3. 이 가이드는 법률 자문이 아니다. 업종·규모에 따라 추가 법령(정보통신망법, 신용정보법, 위치정보법, 전자금융거래법 등)이 적용될 수 있음을 알린다.

## 섹션 지도

<!-- sections:start (scripts/split.py가 갱신) -->
기준 원본: security-handbook-v1.10.md (v1.10, 2026-12-16 검토)

| 섹션 | 파일 | 언제 읽나 | 체크 항목 |
|---|---|---|---|
| §1 기본 원칙 | `references/01-principles.md` | 판단이 애매할 때 원칙 확인 | — |
| §2 설계 단계: 위협 모델링 | `references/02-threat-modeling.md` | 새 기능 설계 전 | 5 |
| §3 입력 검증과 인젝션 | `references/03-input-injection.md` | 폼·API 입력, DB 쿼리, 외부 URL 요청, 셸 명령 | 5 |
| §4 인증 (로그인) | `references/04-authentication.md` | 로그인, 비밀번호, 소셜 로그인, 2단계 인증 | 12 |
| §5 세션과 토큰 | `references/05-session-token.md` | 쿠키, 세션, JWT, 토큰 저장 | 12 |
| §6 권한 (접근 제어) | `references/06-access-control.md` | 남의 데이터 접근 차단(IDOR), 관리자 기능, 권한 | 11 |
| §7 비밀값 관리 | `references/07-secrets.md` | API 키, .env, 비밀값 유출 | 9 |
| §8 개인정보 보호 | `references/08-privacy-kr.md` | 개인정보 수집·저장·마스킹·외부 전송·파기 (국내법) | 16 |
| §9 암호화 | `references/09-cryptography.md` | 해시, 암호화, 랜덤 토큰 | 4 |
| §10 웹 브라우저 보안 (헤더·CSP·CORS·CSRF) | `references/10-browser-security.md` | 보안 헤더, CSP, CORS, CSRF | 15 |
| §11 API 보안 | `references/11-api.md` | API 설계, 레이트 리밋, 웹훅 | 8 |
| §12 파일 업로드 | `references/12-file-upload.md` | 파일·이미지 업로드 | 10 |
| §13 오류 처리와 로깅 | `references/13-errors-logging.md` | 오류 메시지, 로그, 알림 | 11 |
| §14 의존성과 공급망 | `references/14-supply-chain.md` | 패키지 추가, 취약점 검사, CI | 11 |
| §15 인프라·배포 (Cloudflare 등) | `references/15-infra-deploy.md` | 배포, 프록시·CDN(Cloudflare), 서버 설정 | 17 |
| §16 자동화 공격, AI 크롤러, LLM과 개발 에이전트 | `references/16-ai-automation.md` | 봇·AI 크롤러, 서비스 속 LLM·RAG, 코딩 에이전트·MCP, OWASP LLM/에이전트 2026 | 36 |
| §17 배포 전 체크리스트 | `references/17-predeploy-checklist.md` | 배포 전 점검 (전체 확인표) | 30 |
| §18 사고 대응 | `references/18-incident-response-kr.md` | 보안 사고·개인정보 유출 대응과 신고 (국내 기준) | — |
| §19 표준 버전과 웹·API 위험별 검증표 | `references/19-standards-owasp-web-api.md` | 기준 표준 버전·다음 확인일, OWASP 웹 2025·API 2023 위험별 검증표 | — |
| §20 참고 자료 | `references/20-references.md` | 출처 링크 | — |
<!-- sections:end -->

| 별도 참고 파일 | 내용 |
|---|---|
| `references/law-kr-index.md` | 개인정보 보호법·시행령·고시 조문 → 체크 항목 역색인 (자동 생성) |
| `references/kr-ai-law.md` | AI 기본법, 생성형 AI 개인정보 안내서, 국내 AI 보안 가이드, AI 코딩 시 적용되는 기존 법 |
| `references/vuln-sources.md` | 취약점 확인 순서, 출처(CISA KEV, OSV, GHSA, KISA 보호나라 등), 우선순위 기준 |
| `references/vuln-lessons.md` | 주요 사고·연구 사례, 지양 목록(X1~X13), 업데이트·조치, 교차 검증 등급, "왜 해야 하나" 선택지 표 |
| `scripts/vuln_check.py` | npm audit·pip-audit·osv-scanner 결과 → OSV로 CVE 확인 → CISA KEV 대조 → 우선순위 표 (Python 표준 라이브러리, 인터넷 필요) |
| `templates/audit-report.md` | 배포 전 점검 결과 양식 |

## 표준 버전

- OWASP 등 외부 표준을 말할 때는 **몇 년판 기준인지** 함께 말한다. 기준 버전과 다음 확인일은 `references/19-standards-owasp-web-api.md` §19.1에 있다.
- 오늘 날짜가 표의 "다음 확인"을 지났으면, 더 새 판이 나왔을 수 있다고 알리고 가능하면 OWASP 공식 페이지에서 확인한다. 새 판이 있으면 이 가이드의 위험 ID·순위와 다를 수 있음을 밝힌다.
- 특히 LLM·에이전트 목록은 거의 매년 바뀐다.

## 이 가이드를 갱신할 때

이 가이드 자체를 고치거나 새 사례·법령을 추가해 달라는 요청이면, 저장소의 `MAINTENANCE.md` 절차를 따른다. 핵심은 **교차 검증**이다: 기억으로 채우지 말고 이번에 조회한 출처로만 쓰며, 공식 1곳 + 독립 출처 1곳 이상([공식]) 또는 독립 2차 출처 2곳 이상([2차])으로 확인하고, 출처가 1곳뿐이면 [단일 출처]로 표시해 단독 근거로 쓰지 않는다. 숫자·날짜는 원본 데이터로 확인하고, 출처끼리 다르면 차이를 그대로 적는다.

## 답변 원칙

- 근거를 붙인다: 가이드 항목(§N), 법령 조문, 코드 위치.
- [필수]와 [권장]을 섞어 말하지 않는다. 시간이 없으면 [필수]부터 처리하도록 순서를 정한다.
- 고칠 방법은 사용자 프로젝트의 언어·프레임워크에 맞춰 구체적으로 제시한다.
- 비밀값, 실제 개인정보는 예시·로그·출력에 옮겨 적지 않는다.
