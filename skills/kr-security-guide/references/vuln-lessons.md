# 최근 보안 사고 사례집: 지양할 것과 업데이트

> 직접 작성한 참고 파일 (`scripts/split.py`가 건드리지 않음).
> 기록 범위: 사고 2025-03 ~ 2026-12, 연구 2022~ · 확인일: 2026-12-16 · 다음 확인: 2027-01-16 (매월)

큰 사고만 골라 **"무엇을 하지 말아야 하나(지양)"와 "무엇을 업데이트·조치하나"**로 정리했다. 특정 버전 목록은 금방 낡으므로, 현재 프로젝트에 해당하는지는 `references/vuln-sources.md` 절차로 확인한다.

- 표기 (교차 검증 수준, 자세한 기준은 저장소의 `MAINTENANCE.md`):
  - **[공식]** 공식 1곳 이상(CISA KEV·NVD·GHSA·프로젝트 공식 공지) + 독립된 다른 출처 1곳 이상으로 확인
  - **[2차]** 서로 독립된 2차 자료(보안 업체·언론) 2곳 이상으로만 확인. 번호·버전·숫자는 공식 공지로 다시 확인할 것
  - **[단일 출처]** 출처가 1곳뿐. 지양 근거로 단독 사용 금지, 다음 갱신 때 교차 검증 못 하면 삭제
- 각 사례의 **근거** 줄에 확인한 출처를 적는다. "가이드"는 이 사고를 막거나 줄이는 핸드북 항목이다.

---

## 0. 사례에서 뽑은 지양 목록 (코드 리뷰·점검 때 대조)

조치의 이유를 물으면 §5 "선택지와 근거" 표로 답한다.

| # | 지양할 것 | 왜 (대표 사례) | 대신 할 것 | 가이드 |
|---|---|---|---|---|
| X1 | 보안 공지가 나온 프레임워크 업데이트를 "다음 정기 작업"으로 미루기 | 공개 몇 시간 만에 악용 시작 (React2Shell) | 실제 악용(KEV) 등재·치명 등급은 당일 패치 절차 | §14, §17 |
| X2 | 인증·권한 확인을 미들웨어(관문) 한 곳에만 두기 | 헤더 하나로 미들웨어 전체 우회 (Next.js CVE-2025-29927) | 데이터를 읽고 쓰는 지점에서 다시 권한 확인 | §6 |
| X3 | 프레임워크 내부용 헤더·파라미터를 외부 요청에서 그대로 받기 | 같은 사례 | 프록시·CDN에서 내부용 헤더 제거 | §15 |
| X4 | 설치 스크립트(`postinstall` 등)를 기본 허용 | 웜이 설치 순간 실행되어 토큰 탈취·자가 전파 (Shai-Hulud, Nx) | 설치 스크립트 기본 차단, 필요한 패키지만 허용 | §14 |
| X5 | 공개된 지 몇 시간 안 된 새 버전을 바로 설치·배포 | 감염 버전은 대부분 몇 시간~며칠 안에 발견·삭제됨 | 새 버전 지연 설치(예: 3~7일), lock 파일 고정 | §14 |
| X6 | "출처 증명(provenance)이 있으니 안전하다"고 가정 | 정상 릴리스 워크플로를 탈취해 서명까지 붙은 악성 버전 배포 (Mini Shai-Hulud) | 출처 증명 + 지연 설치 + 동작 이상 탐지를 함께 | §14 |
| X7 | 개발 PC·CI에 오래 유효한 배포 토큰·GitHub 토큰을 두기 | 탈취된 토큰으로 다른 패키지까지 감염 (Shai-Hulud, chalk/debug) | 짧은 수명 토큰(OIDC), 배포 계정 2단계 인증, 최소 권한 | §7, §14 |
| X8 | CI 워크플로에서 PR 제목·본문 같은 외부 입력을 셸 명령에 그대로 넣기 | PR 제목 인젝션으로 배포 토큰 탈취 (Nx s1ngularity) | 외부 입력은 환경변수로 넘기고 따옴표 처리, 외부 PR 워크플로 권한 최소화 | §3, §14 |
| X9 | AI 코딩 도구의 권한 확인을 끄는 옵션을 상시 사용 | 악성 패키지가 로컬 AI CLI를 권한 우회 옵션으로 실행해 파일 탈취 (Nx s1ngularity) | 권한 확인 유지, 우회 모드는 격리 환경에서만 | §16.4 |
| X10 | 출처를 모르는 MCP 서버 연결, 에이전트가 MCP 설정을 스스로 고치게 두기 | 악성 MCP 서버·문서 속 지시로 명령 실행 (mcp-remote, Windsurf) | 승인한 MCP만, 설정 변경은 사람 승인, 도구 버전 고정 | §16.4, §16.7 |
| X11 | 외부 데이터를 가져오는 도구(MCP·검색)의 출력을 지시로 취급 | 외부 문서·헤더에 심은 지시가 에이전트에 전달됨 (Context7, Kong MCP) | 도구 출력은 데이터로만 다루고, 쓰기·실행은 별도 승인 | §16.3, §16.4 |
| X12 | 감염 버전을 지우기만 하고 끝내기 | 이미 실행된 악성 코드가 비밀값을 가져감 | 설치한 시스템은 침해로 간주, 모든 비밀값 교체 | §18 |
| X13 | "남이 볼 리 없다"며 PIN·비밀번호 입력 하나로만 지키기 | 손을 가린 키패드 입력 영상(5자리 PIN 30%), 열화상(86%)으로 추론됨. 범용 AI 영상 분석으로 시도 비용이 낮아짐 (4-1, 4-2) | 입력이 노출돼도 혼자서는 통하지 않게: 2단계 인증·패스키·시도 제한, 민감 입력 화면의 녹화 차단 | §4 |

---

## 1. 웹 프레임워크

### 1-1. React2Shell — React Server Components 원격 코드 실행 (CVE-2025-55182) [공식]
- **시기:** 2025-12-03 공개 · CVSS 10.0 · **CISA KEV 2025-12-05 등재** (실제 악용, KEV 조치 기한 2025-12-12, 랜섬웨어 사용 'Known')
- **무슨 일:** React Server Components의 Flight 프로토콜 처리 과정에서 인증 없이 서버 코드를 실행할 수 있었다. React에 의존하는 Next.js, React Router, Waku, RedwoodSDK 등이 영향을 받았다. 공개 몇 시간 만에 국가 배후 그룹의 악용이 보고됐고 암호화폐 채굴·백도어 설치에 쓰였다. (CVE-2025-66478은 중복으로 폐기된 번호)
- **지양:** X1 — "서버 컴포넌트를 직접 안 쓰니 괜찮다"는 확인 없는 판단, 보안 공지 후 업데이트 지연
- **업데이트·조치:** React와 프레임워크를 공지된 패치 버전으로 즉시 올린다. 노출 기간 동안 서버에서 이상 프로세스·외부 연결이 없었는지 확인하고, 의심되면 서버 비밀값을 교체한다.
- **가이드:** §14 의존성, §17 배포 전 확인, §18 사고 대응
- **근거:** CISA KEV 데이터 직접 조회(2026-12-16, 등재일·기한·랜섬웨어 표시) · Rapid7 · The Hacker News. ※ 2차 자료 일부는 조치 기한을 12-26으로 적었으나 KEV 원본은 12-12

### 1-2. Next.js 미들웨어 인증 우회 (CVE-2025-29927) [공식]
- **시기:** 2025-03 공개 · 치명
- **무슨 일:** 내부용 헤더 `x-middleware-subrequest`를 넣은 요청은 미들웨어를 건너뛰었다. 로그인·권한 확인을 미들웨어에만 둔 앱은 인증 없이 보호 페이지에 접근됐다.
- **지양:** X2, X3
- **업데이트·조치:** 패치 버전으로 올린다. 패치 전에는 프록시·CDN에서 해당 헤더를 제거한다. 근본적으로는 데이터 접근 지점에서 권한을 다시 확인한다.
- **가이드:** §6 권한, §15 프록시·CDN
- **근거:** NVD · OSV(GHSA-f82v-jwr5-mffw, 심각도 CRITICAL) · JFrog. CISA KEV 미등재(2026-12-16 확인)

### 1-3. Next.js 2026-10 보안 업데이트 묶음 (React Flight 처리·이미지 최적화 원격 코드 실행 등) [2차]
- **시기:** 2026-10-14 패치 · 공개 공격 코드 존재 (조사 시점 KEV 미등재)
- **무슨 일:** 특정 캐시 설정에서의 React Server Components 원격 코드 실행, `next/og` 이미지 처리 경로의 원격 코드 실행, 자체 호스팅 서버의 SSRF 등 여러 건이 한 번에 고쳐졌다. 보도된 번호: CVE-2026-126187, CVE-2026-96889, CVE-2026-44578.
- **지양:** X1 — 자체 호스팅(직접 운영)하면서 프레임워크 보안 공지를 구독하지 않기
- **업데이트·조치:** 2026-10-14 이후 패치 버전으로 올린다. 정확한 영향 범위와 버전은 Next.js 공식 보안 공지로 확인한다.
- **가이드:** §14, §15
- **근거:** Brandefense · The CyberSec Guru. 공식 공지 미확인 → 번호·버전은 Next.js 보안 공지로 확인할 것

---

## 2. 패키지 공급망 (npm·PyPI)

### 2-1. chalk·debug 등 인기 패키지 탈취 [2차]
- **시기:** 2025-09-08
- **무슨 일:** 피싱 메일로 메인테이너 계정이 탈취되어 chalk, debug 등 18개 패키지에 악성 버전이 배포됐다. 브라우저에서 암호화폐 거래를 가로채는 코드였다.
- **지양:** X5, X7 — 2단계 인증 없는 배포 계정, lock 파일 없이 최신 버전 설치
- **업데이트·조치:** 감염 버전이 lock에 들어갔는지 확인하고 정상 버전으로 고정해 다시 설치한다.
- **가이드:** §14
- **근거:** HCL AppScan · CSB IT (패키지 수 18개는 두 곳 일치)

### 2-2. Shai-Hulud 웜 (1차 2025-09, 2.0 2025-11) [2차]
- **무슨 일:** `postinstall` 스크립트가 설치 순간 실행되어 npm·GitHub·클라우드 토큰을 찾아냈고, 그 토큰으로 피해자가 관리하는 다른 패키지에 자신을 다시 심어 퍼졌다. 2.0에서는 수백 개 패키지(보도 기준 약 800개)가 감염됐다.
- **지양:** X4, X5, X7, X12
- **업데이트·조치:** 설치 스크립트 차단(`npm config set ignore-scripts true`, pnpm은 기본 차단·허용 목록), 감염 버전을 설치했던 PC·CI의 토큰을 모두 교체한다.
- **가이드:** §7, §14, §18
- **근거:** Pulsedive · HCL AppScan · 2.0 규모는 Datadog 집계를 인용한 논문. 감염 패키지 수는 출처마다 다름

### 2-3. Nx "s1ngularity" — AI 코딩 도구를 무기로 쓴 공급망 공격 [공식]
- **시기:** 2025-08-26 (약 4시간 동안 악성 버전 배포)
- **무슨 일:** Nx 저장소의 CI 워크플로가 PR 제목을 셸 명령에 그대로 넣는 취약점이 있었고, 이를 통해 npm 배포 토큰이 탈취됐다. 악성 버전의 설치 스크립트는 피해자 PC에 설치된 **AI 코딩 CLI(Claude, Gemini 등)를 권한 확인을 끄는 옵션으로 실행**해 비밀값과 파일을 찾게 하고, 결과를 공개 GitHub 저장소에 올렸다. 이어서 탈취한 GitHub 토큰으로 비공개 저장소를 공개로 바꿨다. 보도 기준 1천 대 넘는 개발 PC에서 2천 개 넘는 자격증명이 유출됐다.
- **지양:** X4, X7, X8, **X9**
- **업데이트·조치:** GitHub CLI 토큰 폐기(`gh` OAuth 앱 권한 회수), 저장소 공개 여부 점검, 워크플로의 외부 입력 처리 수정.
- **가이드:** §3, §14, §16.4
- **근거:** Nx 공식 사후 분석 · GitGuardian · Socket. 유출 규모 숫자는 GitGuardian·Wiz 집계로 서로 다름

### 2-4. Mini Shai-Hulud — npm·PyPI 교차 감염 웜 (CVE-2026-45321) [2차]
- **시기:** 2026-05-11부터 여러 차례
- **무슨 일:** TanStack 등 170개가 넘는 패키지가 npm과 PyPI에서 감염됐다. 일부는 탈취한 토큰이 아니라 **정상 릴리스 워크플로가 발급받은 OIDC 토큰**으로 배포되어 출처 증명(provenance)까지 정상으로 붙어 있었다. 이후 다른 메인테이너 계정 탈취로 1시간에 수백 개 버전이 배포된 파생 사례도 보고됐다. 같은 해 다른 패키지 그룹과 릴리스 파이프라인 탈취도 이어졌다.
- **지양:** X5, **X6**, X12
- **업데이트·조치:** 감염 버전을 설치한 시스템은 침해된 것으로 보고 비밀값을 교체한다. 새로 공개된 버전의 설치를 지연시킨다. CI 릴리스 워크플로의 권한과 트리거를 점검한다.
- **가이드:** §14, §18
- **근거:** Tenable · Unit 42 · Orca. 패키지·버전 수는 출처마다 다름(169~170+ 패키지)

---

## 3. AI 코딩 도구·MCP

### 3-1. mcp-remote 원격 코드 실행 (CVE-2025-6514) [2차]
- **무슨 일:** 원격 MCP 서버에 연결해 주는 도구가 악성 서버의 응답을 처리하다 사용자 PC에서 명령을 실행할 수 있었다 (보도 CVSS 9.6).
- **지양:** X10
- **업데이트·조치:** 최신 버전으로 올리고, 신뢰하는 MCP 서버에만 연결한다.
- **가이드:** §16.4
- **근거:** CSA 연구 노트 · Valyu MCP CVE 목록. 공식 공지 미확인

### 3-2. AI IDE의 프롬프트 인젝션 → MCP 등록·파일 쓰기 [2차]
- **시기:** 2026
- **무슨 일:** Windsurf에서 HTML 속에 숨긴 지시로 악성 MCP STDIO 서버가 등록되고 명령이 실행되는 문제(CVE-2026-30615), Cursor에서 에이전트가 작업 폴더 밖에 파일을 써서 코드 실행으로 이어지는 문제(CVE-2026-50548)가 보고됐다. 연구자들은 MCP STDIO 방식이 설정된 명령을 그대로 실행하는 구조 자체의 위험도 지적했다(2026-04).
- **지양:** X9, X10 — 출처를 모르는 저장소·웹 문서를 에이전트에 그대로 열기, 에이전트가 MCP 설정 파일을 고치게 두기
- **업데이트·조치:** AI IDE·에이전트를 최신으로 유지하고, MCP 설정 변경은 사람이 승인하게 한다.
- **가이드:** §16.4, §16.7 (ASI04 에이전트 공급망, ASI05 예기치 않은 코드 실행)
- **근거:** CSA 연구 노트(2026-04, 2026-05) · Valyu MCP CVE 목록. Windsurf 건의 패치 여부는 출처끼리 다름 → 공식 공지 확인 필요

### 3-3. 외부 데이터를 가져오는 MCP의 프롬프트 인젝션 [단일 출처]
- **무슨 일:** 문서 검색 MCP(Context7, CVE-2026-75130), API 게이트웨이 MCP(Kong, CVE-2026-13341)에서, 외부 문서나 요청 헤더에 심은 지시가 MCP 출력에 섞여 연결된 코딩 에이전트에 전달됐다.
- **지양:** X11
- **업데이트·조치:** 해당 MCP를 최신으로 올리고, MCP 출력이 쓰기·실행·외부 전송으로 이어지는 경로에 사람 승인을 둔다.
- **가이드:** §16.3, §16.4, §16.7 (LLM01 프롬프트 인젝션, ASI01 목표 탈취)
- **근거:** Context7 건은 Digital Applied 1곳, Kong 건은 Mallory 1곳뿐 → **교차 검증 필요**. 2027-01-16 갱신 때 확인하지 못하면 이 사례를 삭제한다. 지양 X11은 OWASP LLM01·ASI01로도 뒷받침되므로 유지

---

## 4. 입력 관찰 공격 (어깨너머·영상·소리·열)

### 4-1. 영상·열화상으로 PIN·비밀번호 추론 (학술 연구) [공식]
- **무슨 일:** 실제 장비로 재현한 동료 심사 논문들이다.
  - **손으로 가린 ATM PIN** (Cardaioli 외, USENIX Security 2022): 다른 손으로 가리고 누른 키패드 입력을 영상으로 찍어 딥러닝으로 추론했다. 58명 실험에서 **5자리 PIN의 30%를 3번 안에** 맞혔다. 사람이 같은 영상을 보면 평균 7.92%였다. 키패드 일부만 가리는 방법은 효과가 적었고, 키패드 전체를 가려야 했다.
  - **열화상** (Glasgow 대학 ThermoSecure, ACM TOPS, 2022-10): 입력 직후 키에 남은 열을 찍어 AI로 분석했다. 20초 안에 찍으면 비밀번호의 86%, 30초 76%, 60초 62%를 맞혔다. 열화상 카메라는 수십만 원대로 살 수 있다.
- **지양:** X13 — PIN·비밀번호 하나만으로 결제·출입·관리자 기능을 지키기
- **업데이트·조치 (개발자 선택지는 §5 표):** 노출돼도 단독으로는 통하지 않게 2단계 인증·패스키·생체 인증을 쓴다. 시도 횟수를 제한한다. 앱에서는 민감 입력 화면의 녹화·캡처를 막는다(Android `FLAG_SECURE` 등). 눌린 키를 크게 강조하는 화면 효과와 키별로 다른 소리를 줄인다.
- **가이드:** §4 인증
- **근거:** USENIX 발표 페이지 · arXiv 2110.08113 · TU Delft 저장소 (ATM PIN). Glasgow 대학 발표 · CTV News · PetaPixel (열화상)

### 4-2. GPT-6.3 Astra 영상 속 키 입력 추론 주장 (2026-12) [단일 출처]
- **확인된 사실 [공식]:** OpenAI는 2026-12-11 GPT-6.3 Astra를 공개하며, 모델이 영상 속 움직임과 소리를 직접 인식한다고 밝혔다. 공식 발표에는 키 입력·비밀번호 추론에 대한 언급이 없다.
- **주장 [단일 출처]:** Reddit(r/OpenAI) 사용자 한 명이 자기 키보드 입력을 휴대폰으로 찍어 올렸더니(키보드는 화면 밖), 영어 단어 8개를 맞히고 비밀번호로 보이는 부분은 가렸다고 했다. 같은 사람의 두 번째 시도에서 무작위 문자·숫자 문자열은 대부분 맞히지 못했다. 본인도 영상보다 **소리**가 주로 쓰였다고 했다. 소리를 끈 비교와 다른 사람의 재현은 없다. Threads·X에서 "영상만으로 비번 추론"으로 퍼진 게시물들은 이 한 사례를 옮긴 것으로 보여 독립 출처로 세지 않는다.
- **의미:** 새 능력이 증명된 것은 아니다. 다만 4-1처럼 논문에서 이미 확인된 공격을, 전용 모델 학습 없이 누구나 쓰는 AI로 시도해 볼 수 있게 됐다는 점이 달라졌다. 숫자 키패드(도어락·ATM·휴대폰 PIN)를 대상으로 한 테스트는 찾지 못했다.
- **지양:** X13
- **업데이트·조치:** 4-1과 같다. 사용자 안내 문구에 "카메라·화면 공유·녹음 중에는 비밀번호를 입력하지 마세요"를 넣는 것도 고려한다.
- **가이드:** §4 인증, §16.2 자동화 남용과 AI 사칭
- **근거:** OpenAI 공식 발표(기능) · Pillitteri 분석(2026-12-13, "테스트로는 확인되지 않는다"는 결론) · 원 게시물을 옮긴 Threads·X 게시물. 2027-01-16 갱신 때 독립 재현이나 공식 언급을 찾지 못하면 '주장' 부분은 삭제하고 4-1만 남긴다

---

## 5. 선택지와 근거 — "왜 그렇게까지 해야 하나요?"에 답할 때

조치를 강제하기보다 **실제 사례를 근거로 보여주고 수준을 고르게** 한다. 서비스 규모·데이터 민감도·팀 여력에 맞춰 고르고, 고른 수준과 이유를 기록한다 (해당 없음·예외 기록 원칙은 핸드북 머리말).

| 조치 | 흔한 반론 | 근거 사례 | 최소 | 권장 | 강화 | 치르는 비용 |
|---|---|---|---|---|---|---|
| 보안 공지 당일 패치 | "다음 스프린트에 같이 하죠" | 1-1 (공개 몇 시간 만에 악용, KEV 등재 2일) | 프레임워크 보안 공지·KEV 구독 | KEV 등재·치명 등급은 24시간 안에 배포 | 의존성 자동 PR + 자동 테스트 후 배포 | 급한 배포의 회귀 위험 |
| 데이터 접근 지점에서 권한 재확인 | "미들웨어에서 이미 막는데요" | 1-2 (헤더 하나로 미들웨어 우회) | 보호된 작업마다 사용자·대상·행위 권한 확인 | API와 예약 작업에 공통 정책 적용 | 권한 회수 뒤 모든 실행 경로에서 거부되는지 자동 검증 | 확인 코드 중복 |
| 설치 스크립트 차단·지연 설치 | "다들 그냥 npm install 하는데요" | 2-2, 2-3, 2-4 (설치 순간 토큰 탈취·자가 전파) | lock 파일 + `npm ci` | 설치 스크립트 기본 차단·허용 목록, 새 버전 3일 지연 | 7일 지연 + 사내 미러·승인된 패키지만 | 일부 패키지 수동 허용, 최신 기능 지연 |
| 배포 토큰 단기화·2단계 인증 | "토큰 교체 번거로워요" | 2-1, 2-2, 2-4 | 배포 계정 2단계 인증 | OIDC 기반 배포(장기 토큰 없음) | 릴리스 승인자 2인 | 배포 절차 추가 |
| CI 외부 입력 격리 | "PR 제목인데 뭐가 위험해요" | 2-3 (PR 제목 인젝션 → 토큰 탈취) | 외부 입력은 환경변수로, 따옴표 처리 | 외부 PR 워크플로 권한 읽기 전용 | 외부 기여는 승인 후 실행 | 기여자 대기 시간 |
| AI 에이전트 권한 확인 유지 | "매번 승인 누르기 귀찮아요" | 2-3 (악성 패키지가 권한 우회 옵션으로 AI CLI 실행), 3-2 | 개인 주 PC에서 우회 모드 금지 | 허용 목록 명령만 자동 승인 | 컨테이너·VM에서만 자율 실행 | 작업 속도 |
| MCP 서버 승인제 | "공식 마켓에 있는 건데요" | 3-1, 3-2, 3-3 | 쓰는 MCP 목록 관리·버전 고정 | 설정 변경은 사람 승인 | 사내 검토를 거친 MCP만 | 도구 도입 지연 |
| PIN·비밀번호가 노출돼도 버티게 | "누가 영상까지 찍겠어요" | 4-1 (가린 손 PIN 30%, 열화상 86%), 4-2 | 시도 횟수 제한, 입력 마스킹 | 2단계 인증 또는 패스키·생체로 비밀 입력 자체를 줄임, 민감 화면 녹화 차단 | 결제·출입 PIN에 무작위 배열 키패드 추가 | 무작위 배열은 입력이 느려지고 접근성이 떨어짐 |
| 감염 시 비밀값 전부 교체 | "패키지 지웠으니 됐잖아요" | 2-2, 2-4 (설치 즉시 실행·유출) | 그 PC·CI의 토큰 교체 | 접근 가능했던 모든 비밀값 교체 | 기기 초기화 | 교체 작업량 |

- 표의 "근거 사례"를 인용할 때는 사례의 등급([공식]/[2차]/[단일 출처])을 함께 밝힌다. [단일 출처]만으로 "필수"를 주장하지 않는다.
- 새 사례를 추가하면 이 표에서 해당 조치의 근거 칸을 갱신하고, 맞는 조치가 없으면 행을 추가한다.

---

## 6. 출처

- CISA KEV 카탈로그 (React2Shell 등재 확인): https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Rapid7 — React2Shell (CVE-2025-55182): https://rapid7.com/blog/post/etr-react2shell-cve-2025-55182-critical-unauthenticated-rce-affecting-react-server-components
- The Hacker News — React2Shell CISA KEV 등재: https://thehackernews.com/2025/12/critical-react2shell-flaw-added-to-cisa.html
- NVD — CVE-2025-29927: https://nvd.nist.gov/vuln/detail/CVE-2025-29927
- JFrog — Next.js 미들웨어 우회: https://jfrog.com/blog/cve-2025-29927-next-js-authorization-bypass/
- Brandefense — Next.js 2026 RCE 패치: https://brandefense.io/security-news/next-js-rce-flaws-check-patch-landed/
- HCL — chalk·Shai-Hulud: https://www.hcl-software.com/blog/appscan/septembers-npm-double-feature-when-chalk-went-dark-and-shai-hulud-surfaced
- Pulsedive — Shai-Hulud: https://blog.pulsedive.com/npm-compromise-the-wrath-of-the-shai-hulud-supply-chain-attack/
- Nx 공식 사후 분석 (s1ngularity): https://nx.dev/blog/s1ngularity-postmortem
- GitGuardian — s1ngularity 자격증명 유출: https://blog.gitguardian.com/the-nx-s1ngularity-attack-inside-the-credential-leak/
- Tenable — Mini Shai-Hulud FAQ: https://www.tenable.com/blog/mini-shai-hulud-frequently-asked-questions
- Unit 42 — npm 위협 동향: https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/
- CSA — MCP 설계 문제 연구 노트: https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-by-design-rce-ox-security-20260420-csa/
- Valyu — MCP·AI 에이전트 CVE 목록: https://www.valyu.ai/blogs/mcp-ai-agent-vulnerabilities
- CSA — MCP 보안 위기 연구 노트: https://labs.cloudsecurityalliance.org/research/csa-research-note-mcp-security-crisis-20260504-csa-styled/
- Digital Applied — Context7 MCP (단일 출처): https://www.digitalapplied.com/blog/context7-mcp-prompt-injection-cve-2026-75130
- Mallory — Kong MCP (단일 출처): https://mallory.ai/stories/01a25b90-0ab9-730e-a486-8446f245eb9c
- The CyberSec Guru — Next.js 2026 RCE: https://thecybersecguru.com/exploits/nextjs-critical-rce-vulnerabilities-cve-2026-96889/
- CSB IT — chalk·debug·Shai-Hulud: https://www.csb-it.hu/en/blog/npm-supply-chain-attack
- Socket — Nx 패키지 탈취: https://socket.dev/blog/nx-packages-compromised
- Orca — TanStack 공급망 웜: https://orca.security/resources/blog/tanstack-npm-supply-chain-worm/
- USENIX Security 2022 — Hand Me Your PIN!: https://www.usenix.org/conference/usenixsecurity22/presentation/cardaioli · arXiv: https://arxiv.org/abs/2110.08113 · TU Delft: https://research.tudelft.nl/en/publications/hand-me-your-pin-inferring-atm-pins-of-users-typing-with-a-covere
- Glasgow 대학 — ThermoSecure: https://www.gla.ac.uk/news/archiveofnews/2022/october/headline_885914_en.html · CTV News: https://www.ctvnews.ca/sci-tech/article/thermal-imaging-and-ai-can-be-used-to-crack-passwords-in-seconds-study-finds/ · PetaPixel: https://petapixel.com/2022/10/11/thermal-cameras-and-ai-can-be-used-to-crack-passwords-new-study-warns
- OpenAI — Introducing GPT-6.3 Astra: https://openai.com/index/introducing-gpt-6-3-astra/
- Pillitteri — Astra 키 입력 테스트 분석: https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test
- 원 주장 전파 게시물 (독립 출처 아님): https://x.com/TrungTPhan/status/2131925071069663676 · https://www.threads.com/share/_2crJovkm

## 7. 사례 추가 기준 (매월 검토 때)

- 추가: CISA KEV에 오른 웹·프레임워크 취약점, 생태계 규모의 공급망 공격, AI 코딩 도구·MCP의 원격 코드 실행·권한 우회, 새 기술로 비용이 크게 낮아진 기존 공격 (예: 4-2)
- 추가하지 않음: 특정 제품 한정·영향 작은 취약점 (그건 점검 때 `vuln-sources.md` 절차로 잡힌다)
- 새 사례가 기존 지양 목록(X1~)에 안 맞으면 지양 항목을 새로 만들고, 핸드북에 대응 항목이 없으면 핸드북 개정 후보로 `MAINTENANCE.md` 기록에 남긴다.
