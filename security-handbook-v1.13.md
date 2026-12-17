# 보안 개발 가이드 · 웹, API, AI

v1.13 · 2026-12-17 검토 · 검토 주기 1개월 · 다음 정기 검토 2027-01-16

v1.13에서는 §6에 내부망·사설 IP에서 온 요청이라는 이유로 관리 기능의 인증을 생략하지 않는 기준을 추가했다.

v1.12에서는 §6에 서버가 사용자를 대신해 호출하는 API의 기준을 추가하고, 인가 정책을 적용할 위치, 외부 작업의 응답 유실 처리, 공개 API 문서의 범위를 명확히 했다. 이미지 공개본과 SRI 점검 기준을 연결하고 배포 점검에서 미확인과 부분 적용을 구분했다.

v1.11에서는 §6에 클라이언트가 보낸 값으로 인증·권한을 주지 않기와 조직·사이트 범위 값의 소속 확인, §15에 API 문서·모니터링 엔드포인트의 운영 노출 차단을 추가하고, §7 키 분리 항목에 서비스별 클라우드 키를 덧붙였다. 겹치던 항목도 정리했다(조직 범위 확인을 IDOR 항목에, 로그 비밀값을 §13에 합치고, 세션·MFA·만료는 한 섹션에만 둠).

v1.10에서는 §6에 권한 기본 거부, §7에 Docker 빌드 인자 비밀값 금지, §12에 업로드 인증과 서버가 정하는 소유자, §14에 CI 배포의 OIDC 단기 자격증명을 추가하고, §7 비밀 파일 제외 항목에 이미 추적 중인 파일의 추적 해제, §11 웹훅 항목에 서명을 주지 않는 콜백의 발신자 확인, §13 남기지 말 것에 쿼리·폼 파라미터 전체를 덧붙였다.

v1.9에서는 §4에 로그인 없이 링크·접근 코드로 들어오는 기능, §13에 나중에 다툼이 생길 수 있는 사용자 행위 기록을 추가하고, §6 상태 변경 항목에 끝난 상태의 변경 거부, §15 개발용 우회 항목에 테스트용 분기를 덧붙였다.

v1.8에서는 미국 NIST SSDF(SP 800-218 v1.1)를 기준에 추가하고, §14에 취약점 조치 기한, §15에 안전한 기본 설정, §18 회고에 같은 유형 취약점 제거를 반영했다.

v1.7에서는 §2에 관리자가 계정을 발급하는 서비스 조건, §4에 외부 IdP(SSO)에 인증을 맡길 때의 판정, §6에 권한 부여 기능의 권한 상승 방지와 외부 시스템 호출 전 상태 선점, §14에 직접 넣은 라이브러리 목록 관리를 추가하고, §15의 개발용 우회 항목을 구체화했다.

v1.6에서는 §2에 배포 환경·테넌트 격리·AI 코딩 방식에 따라 검증 대상을 고르는 예시를 추가했다.

v1.5에서는 §8에 민감정보 처리 근거와 처리방침 공개 점검을 추가하고, §18에 유출등의 가능성 통지와 피해자 권리 안내를 반영했다.

v1.4에서는 §4에 비밀번호·PIN 입력이 영상·열화상·소리로 노출되는 경우의 대응을 [권장]으로 추가했다. 근거 연구와 선택지는 스킬의 사례집(`references/vuln-lessons.md` 4-1, 4-2, §5)에 있다.

v1.3에서는 검토 주기를 1개월로 줄이고, §19에 기준 표준 버전 표와 OWASP 웹(2025)·API(2023) 위험 20개의 검증표를 추가하고, ASVS 기준 버전(5.0.0)을 명시했다. 참고 자료는 §20으로 옮겼다.

v1.2에서는 §16.6에 AI 운영 통제를 추가하고 §16.7에서 OWASP의 두 2026년판 위험 20개를 검증 기준과 연결했다. §17과 §18에 배포 및 복구 절차를 반영했다.

어떤 프로젝트든 개발할 때 옆에 두고 보는 체크리스트입니다. 특정 서비스용이 아니라 웹·API 서비스 전반에 적용됩니다.

- 기준: OWASP Top 10 (2025), OWASP ASVS (5.0.0), NIST SSDF (1.1), OWASP Cheat Sheet Series, OWASP API Security Top 10 (2023), OWASP Top 10 for LLM Applications (2026), OWASP Top 10 for Agentic Applications (2026), 개인정보 보호법
- 사용법: 기능을 만들 때 해당 섹션을 훑어보고, 배포 전에는 **§17 배포 전 체크리스트**를 처음부터 끝까지 확인합니다.
- **[필수]** 해당 기능이 있으면 배포 전에 충족한다. 누락 시 직접적인 무단 접근·복구 불가·비용 피해가 가능하거나 핵심 통제가 사라진다. 동등한 대책은 검증 결과를 남긴다.
- **[권장]** 추가 방어 효과가 있으나 환경·호환성·오탐 비용에 따라 대안이 달라진다. 생략 사유를 남긴다.
- 등급은 이 문서의 설계 판단이다. 각 링크는 관련 표준이나 구현 자료이며 개별 등급을 출처가 그대로 요구한다는 뜻은 아니다. 법적 의무가 적용되면 내부 등급보다 우선한다.
- 해당 없음은 적용 조건과 사유를 기록한다. 예외는 승인자·대체 통제·만료일·재검증 결과를 남긴다. 매월, 또는 법령·인증 방식·모델·도구 변경 시 관련 항목을 다시 검토한다.
- 각 표준의 기준 버전과 다음 확인일은 §19.1에 있다. AI 계열 표준은 거의 매년 개정되므로 정기 검토 때 먼저 확인한다.
- §2는 설계 질문, §17은 본문의 등급과 근거를 따르는 배포 확인표다. 프로젝트별로 복사해 테스트 결과나 로그 위치를 남긴다.

---

## 목차
1. 기본 원칙
2. 설계 단계: 위협 모델링
3. 입력 검증과 인젝션
4. 인증 (로그인)
5. 세션과 토큰
6. 권한 (접근 제어)
7. 비밀값 관리
8. 개인정보 보호
9. 암호화
10. 웹 브라우저 보안 (헤더·CSP·CORS·CSRF)
11. API 보안
12. 파일 업로드
13. 오류 처리와 로깅
14. 의존성과 공급망
15. 인프라·배포 (Cloudflare 등)
16. 자동화 공격, AI 크롤러, LLM과 개발 에이전트
17. 배포 전 체크리스트
18. 사고 대응
19. 표준 버전과 웹·API 위험별 검증표
20. 참고 자료

---

## 1. 기본 원칙

| 원칙 | 의미 | 예시 |
|---|---|---|
| 클라이언트를 믿지 않는다 | 브라우저·앱에서 온 값은 전부 조작될 수 있다 | 가격·권한·점수는 서버가 계산하고, 화면의 숨김 처리는 보안이 아니다 |
| 기본은 거부 | 명시적으로 허용한 것만 통과시킨다 | 허용 목록(allowlist) 방식의 검증, 모든 API는 기본으로 인증 필요 |
| 최소 권한 | 필요한 만큼만 권한을 준다 | DB 계정은 필요한 테이블만, API 키는 필요한 범위만 |
| 심층 방어 | 한 겹이 뚫려도 다음 겹이 막는다 | WAF가 있어도 앱에서 입력 검증, CSP가 있어도 출력 이스케이프 |
| 최소 수집 | 필요 없는 데이터는 받지 않고, 쓴 데이터는 지운다 | 생년월일 대신 연령대, 보관 기한 지나면 자동 삭제 |
| 안전한 실패 | 오류가 나면 "막힌 상태"로 끝난다 | 권한 확인 중 예외 → 거부, 외부 검증 서비스 장애 → 통과시키지 않음 |
| 직접 만들지 않는다 | 암호·인증·파서는 검증된 라이브러리를 쓴다 | 비밀번호 해시를 SHA-256으로 직접 구현하지 않기 |

---

## 2. 설계 단계: 위협 모델링

기능을 만들기 전에 5분만 아래 질문에 답해 둡니다.

- [ ] **무엇을 지키나?** (개인정보, 결제, 관리자 권한, 서비스 가용성)
- [ ] **누가 공격하나?** (일반 사용자, 다른 회원, 봇, 내부자, AI 에이전트)
- [ ] **어디로 들어오나?** (입력 폼, API, 파일 업로드, 웹훅, 외부 연동, 관리자 화면)
- [ ] **뚫리면 무슨 일이 생기나?** (유출 규모, 금전 피해, 법적 책임)
- [ ] **어떻게 알아차리나?** (로그, 알림, 지표)

### 배포 환경과 개발 방식에 맞춰 검증하기

설계 기록에 **서비스가 어디에서 실행되는지**, **여러 고객이 무엇을 공유하는지**, **코드를 만드는 사람과 도구가 어디까지 접근할 수 있는지**를 적는다. 아래에서 해당하는 행을 모두 고르고, 릴리스 기록에 검증 결과와 확인하지 못한 범위를 남긴다.

| 적용 조건 | 점검할 대상 | 검증 예시 |
|---|---|---|
| 사내 서버나 고객사 장비에 설치하는 온프레미스 (§6·14·15) | 사내망 사용자, 원격 유지보수 계정, 패치와 백업 복원을 맡은 주체 | 일반 사내 계정으로 관리자 작업이 거부되는지 확인한다. 설치된 버전을 기준으로 누가 패치를 적용하고 복원 결과를 확인하는지 기록한다. |
| 외부 통신이 제한된 개발망·운영망 (§14·15) | 업데이트 반입 경로와 의존성 검사에 쓰는 취약점 데이터 | 반입한 패키지를 승인된 배포본과 대조한다. 오프라인 검사 결과에는 데이터 기준일을 적고, 외부 조회가 필요한 항목은 확인할 때까지 미확인으로 남긴다. |
| 여러 고객사가 데이터 저장소나 운영 도구를 공유하는 서비스 (§6·11·15) | 고객별 접근 범위, 내보내기 작업, 백업 복원 대상 | 가상 고객 A·B를 만들어 A의 내보내기에 B의 행이 없는지 확인한다. 고객별 설치라도 복원 도구를 공유하면 격리된 시험 환경에서 A 담당자가 B를 복원 대상으로 지정할 수 없는지 확인한다. |
| 가입 없이 관리자가 계정을 발급하는 서비스(§4·6·8·13) | 사용자 개인정보와 접속기록, 위임 관리자의 관리 범위, 외부 IdP·메일·메신저 연동 | 발급한 계정의 사용자도 정보주체이므로 §8의 처리방침·접속기록 항목을 함께 본다. 위임 관리자 계정으로 범위 밖 사용자의 역할 변경이 거부되는지 확인한다. 인증을 외부 IdP에 맡겼다면 §4에서 IdP가 맡는 항목과 앱이 맡는 항목을 나눠 적는다. |
| AI가 코드를 작성·수정하는 개발 방식(바이브코딩, §7·16.4) | 모델에 전달하는 파일·로그, 에이전트의 명령 실행 권한, 배포 자격증명 | 테스트용 표식과 가상 데이터로 도구에 전달되는 범위를 확인한다. 개발용 계정에서 운영 자격증명을 읽거나 운영 배포를 실행할 수 없는지 유효 권한을 확인하고 생성된 변경은 일반 변경과 같은 테스트·리뷰를 거친다. |

예를 들어 고객사 내부망에 설치할 서비스를 외부 AI 코딩 도구로 개발한다면, 설치 후 서비스의 통신 경로와 개발 중 도구로 전송되는 자료를 따로 기록한다. 배포 환경의 데이터가 테스트 로그나 오류 보고서를 통해 개발 환경으로 이동하는지도 확인한다.

판단 근거(2026-12-16 확인) · [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) · [OWASP AI 에이전트 보안 지침](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

### STRIDE로 위협 분류하기

| 위협 | 질문 | 대표 대응 |
|---|---|---|
| Spoofing (위장) | 남인 척할 수 있나? | 인증, 서명 |
| Tampering (변조) | 데이터를 바꿀 수 있나? | 서버 검증, 무결성 서명 |
| Repudiation (부인) | 했는데 안 했다고 할 수 있나? | 감사 로그 |
| Information disclosure (유출) | 볼 수 없는 걸 볼 수 있나? | 접근 제어, 암호화, 마스킹 |
| Denial of service (마비) | 서비스를 멈출 수 있나? | 레이트 리밋, 크기 제한, 타임아웃 |
| Elevation of privilege (권한 상승) | 더 높은 권한을 얻을 수 있나? | 서버 측 권한 확인 |

---

## 3. 입력 검증과 인젝션

### 입력 검증
- [ ] **[필수]** 모든 입력은 **서버에서** 검증한다. 프런트 검증은 편의 기능일 뿐이다.  
  **판단 근거** 직접 호출한 요청에는 화면 검증이 적용되지 않는다. · [Input_Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [ ] **[필수]** 형식·길이·범위·허용 값을 **허용 목록**으로 정의한다. (스키마 검증 라이브러리: zod, joi, ajv, pydantic 등)  
  **판단 근거** 형식만 맞아도 범위를 벗어나면 업무 규칙이 깨진다. · [Input_Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [ ] **[필수]** 요청 본문 크기, 배열 길이, 문자열 길이, 중첩 깊이에 상한을 둔다.  
  **판단 근거** 작은 요청도 중첩과 반복으로 메모리를 소진시킬 수 있다. · [Input_Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [ ] **[필수]** 입력 DTO에 수정 가능한 필드만 매핑하고 나머지는 거부하거나 무시한다.  
  **판단 근거** 일반 사용자가 관리자 전용 속성을 바꾸면 권한이 상승한다. · [Input_Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [ ] **[권장]** 검색어·표시명 등은 필요에 따라 NFC를 적용한다. 서명 대상 원문과 토큰은 임의 변환하지 않는다.  
  **판단 근거** 표기 차이로 인한 중복을 줄이지만 일괄 변환은 원문을 훼손한다. · [Input_Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

### 인젝션
| 종류 | 원인 | 대응 |
|---|---|---|
| SQL 인젝션 | 문자열을 이어 붙여 쿼리 작성 | 값과 쿼리 구조를 분리하도록 바인딩 파라미터(prepared statement)만 사용. 컬럼·정렬 이름은 허용 목록으로 |
| NoSQL 인젝션 | `{ "$gt": "" }` 같은 객체가 조건으로 들어감 | 타입 검증(문자열이어야 할 곳에 객체 거부) |
| 명령어 인젝션 | `exec("convert " + 파일명)` | 셸을 거치지 않는 API(`execFile`, 인자 배열) 사용, 사용자 값으로 명령어 만들지 않기 |
| 경로 탐색 | `../../etc/passwd` | 파일명은 서버가 생성(ID), 최종 경로가 허용 폴더 안인지 확인 |
| XSS | 사용자 입력을 HTML에 그대로 출력 | 프레임워크 기본 이스케이프 사용, `innerHTML`·`dangerouslySetInnerHTML` 금지(불가피하면 DOMPurify), CSP |
| 템플릿 인젝션 | 사용자 입력을 템플릿 문법으로 해석 | 사용자 입력을 템플릿 자체로 쓰지 않기 |
| SSRF | 사용자가 준 URL을 서버가 요청 | 허용 도메인 목록, 내부 IP(127.0.0.1, 10.x, 169.254.169.254 등) 차단, 리다이렉트 따라가지 않기 |
| 헤더·로그 인젝션 | 값에 줄바꿈(`\r\n`) 포함 | 헤더·로그에 쓰기 전 줄바꿈 제거 |
| 정규식 DoS (ReDoS) | `(a+)+` 같은 정규식에 긴 입력 | 입력 길이 제한 후 정규식 적용, 중첩 반복 패턴 피하기 |
| 역직렬화 | 외부 데이터가 임의 객체로 복원됨 | 안전한 파서와 고정 스키마 사용. JSON도 타입·깊이 검증, 임의 클래스 생성 차단 |
| 프로토타입 오염 (JS) | `__proto__` 키가 병합됨 | `__proto__`, `constructor`, `prototype` 키 거부, `Object.create(null)` 사용 |

---

## 4. 인증 (로그인)

> 로그인을 외부 IdP(기업 SSO, 소셜 로그인)에 맡기면 비밀번호 저장·시도 횟수 제한·MFA 같은 항목은 IdP가 맡는다. 이때는 해당 없음으로 끝내지 말고 "IdP에서 충족"과 확인한 근거(정책 문서, 담당자)를 적는다. 앱 쪽에서는 아래 OIDC 검증, 필요한 인증 강도 확인, 운영에서 자체 로그인 차단(§15)을 점검한다.

- [ ] **[필수]** 신규 서비스는 Argon2id를 우선하고 불가하면 scrypt를 검토한다. bcrypt는 레거시 호환용으로 두고 이전 계획을 세운다.  
  **판단 근거** 저장소 유출 시 대량 대입 비용을 높인다. · [Password_Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [ ] **[필수]** 로그인 시도 횟수 제한 (계정별 + IP별). 예: 5회 실패 시 점점 길어지는 대기.  
  **판단 근거** 계정과 접속지 중 한 축만 제한하면 분산 시도나 공유망 오탐을 놓친다. · [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [ ] **[필수]** 비밀번호는 전용 verify 함수로 검증하고 고정 길이 비밀값은 상수 시간 비교 API를 쓴다.  
  **판단 근거** 직접 비교하면 해시 매개변수 처리와 시간 차이 방어를 빠뜨리기 쉽다. · [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [ ] **[필수]** 로그인 실패 메시지는 "아이디 또는 비밀번호가 올바르지 않습니다"로 통일 (계정 존재 여부 노출 금지). 비밀번호 찾기도 같은 원칙.  
  **판단 근거** 응답 차이가 회원 명단을 드러낼 수 있다. · [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [ ] **[필수]** NIST 기준을 채택할 때 단일 인증은 최소 15자, 항상 MFA와 함께 쓸 때만 최소 8자까지 허용한다. 유출·흔한 비밀번호를 거부하고 침해 근거 없이 주기적 변경을 강제하지 않는다.  
  **판단 근거** 단일 인증은 비밀번호 유출·추측을 보완할 독립 요소가 없다. · [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [ ] **[필수]** 운영 관리자 계정은 MFA를 강제한다(클라우드 특권 계정은 §15). 피싱 방지형 패스키나 보안 키를 우선하고 복구 경로도 보호한다.  
  **판단 근거** 관리자 계정 하나로 전체 데이터에 접근할 수 있다. · [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [ ] **[필수]** OIDC는 서명·발급자·대상·만료를 검증하고 (iss, sub)로 식별한다. 기존 계정 연결 전 재인증한다. 코드 흐름은 PKCE를 사용하고 요청에 결합한 state와 사용한 nonce를 확인한다.  
  **판단 근거** 같은 이메일이 재할당되거나 여러 발급자에서 쓰일 수 있다. · [OIDC](https://openid.net/specs/openid-connect-core-1_0.html#ClaimStability)
- [ ] **[필수]** 비밀번호 재설정 토큰: 1회용, 짧은 만료(15~60분), 해시해서 저장, 사용 후 기존 세션 모두 종료.  
  **판단 근거** 재설정 링크가 반복 사용되면 새 비밀번호도 보호하지 못한다. · [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [ ] **[필수]** 로그인 없이 링크나 접근 코드로 들어오는 기능(문자·메일로 보낸 동의·설문·서명·예약 확인 링크)은 코드를 서버에서 대상(사람·문서)과 묶어 확인하고, 추측할 수 없게 만들고(64비트 이상 무작위 권장), 시도 횟수를 제한하고, 사용한 뒤나 기한이 지나면 무효로 한다. 링크 하나로 법적·금전적 효력이 있는 행위가 끝나면 휴대폰 인증 같은 본인 확인을 추가한다.  
  **판단 근거** 링크가 전달·유출되거나 코드를 대입하면 다른 사람 이름으로 행위가 남는다. 코드가 대상과 묶여 있지 않으면 다른 건에도 쓰인다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (6.6.2·6.6.3·6.4.1)
- [ ] **[필수]** 기본 계정·기본 비밀번호를 남겨 두지 않는다.  
  **판단 근거** 공통 초기 자격증명이 남으면 인증이 무력화된다. · [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [ ] **[필수]** 인증을 IdP에 맡겼는데 특정 기능(관리자, 승인, 대량 내보내기)에 MFA 같은 인증 강도가 필요하면, IdP가 돌려준 정보(OIDC `acr`·`amr`, 인증 시각)로 앱이 직접 확인한다.  
  **판단 근거** IdP 정책이 바뀌거나 예외 계정이 생겨도 앱은 알아차리지 못한다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (6.8.4)
- [ ] **[권장]** 비밀번호·PIN이 입력 중에 노출돼도 그것만으로는 통하지 않게 한다. 결제·출입·관리자 기능은 2단계 인증이나 패스키·생체 인증을 함께 쓰고, 앱의 민감 입력 화면은 화면 녹화·캡처를 막는다(Android `FLAG_SECURE` 등). 눌린 키를 크게 강조하는 효과와 키마다 다른 소리를 줄인다. 무작위 배열 키패드는 입력 속도와 접근성 비용을 따져 선택한다.  
  **판단 근거** 손으로 가린 키패드 입력 영상으로 5자리 PIN의 30%를 3번 안에 맞혔고(USENIX Security 2022), 입력 직후 열화상으로 비밀번호의 86%를 맞혔다(Glasgow 대학, 2022). 범용 AI가 영상·소리를 직접 분석하면서 이런 시도의 비용이 낮아지고 있다. · [Hand Me Your PIN!](https://www.usenix.org/conference/usenixsecurity22/presentation/cardaioli) · [ThermoSecure](https://www.gla.ac.uk/news/archiveofnews/2022/october/headline_885914_en.html)

---

## 5. 세션과 토큰

- [ ] **[필수]** 세션 쿠키는 HttpOnly, Secure, 기본 SameSite=Lax 또는 Strict로 설정한다. 교차 사이트가 필요한 경우 None과 Secure 및 별도 CSRF 방어를 적용한다. __Host-는 Path=/, Domain 생략이 필요하다.  
  **판단 근거** 스크립트 접근과 평문 전송을 줄인다. 하위 도메인 공유가 필요하면 범위를 별도 검토한다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ ] **[필수]** 로그인 성공 시 세션 ID를 새로 발급한다 (세션 고정 공격 방지).  
  **판단 근거** 로그인 전에 알려진 세션이 인증 후에도 유효해질 수 있다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ ] **[필수]** 로그아웃 시 서버에서도 세션을 무효화한다.  
  **판단 근거** 브라우저에서만 지우면 복제한 세션이 남는다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ ] **[필수]** 세션·토큰에 만료가 있다 (유휴 만료 + 절대 만료).  
  **판단 근거** 방치된 기기와 장기간 재사용되는 자격증명의 노출 기간을 제한한다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ ] **[필수]** 세션·액세스 토큰은 URL에 넣지 않는다. 링크로 보내는 일회성 토큰(§4)은 로그에서 제외하고, 교환 후 깨끗한 URL로 이동한다.  
  **판단 근거** URL은 방문 기록과 중간 로그에 남는다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
### JWT를 사용할 때
- [ ] **[필수]** 허용한 알고리즘과 신뢰 키로 서명을 검증하고 실패하면 거부한다.  
  **판단 근거** 검증 방식을 입력에 맡기면 신뢰 기준이 흔들린다. · [JSON_Web_Token_for_Java](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
- [ ] **[필수]** `exp`, `iss`, `aud`를 검증한다.  
  **판단 근거** 다른 서비스용 토큰이나 만료된 토큰의 사용을 막는다. · [JSON_Web_Token_for_Java](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
- [ ] **[필수]** 액세스 토큰은 짧게 유지하고 갱신 토큰은 회전·재사용 탐지 또는 송신자 결합으로 보호한다.  
  **판단 근거** 유출된 갱신 자격증명이 장기간 새 토큰을 만들 수 있다. · [JSON_Web_Token_for_Java](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
- [ ] **[필수]** 민감한 클레임을 최소화한다. 서명형 JWS와 암호화형 JWE의 보호 범위를 구분한다.  
  **판단 근거** 서명형 JWT의 본문은 읽을 수 있다. · [JSON_Web_Token_for_Java](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
- [ ] **[권장]** 즉시 폐기가 필요하면 서버 측 폐기 목록이나 세션 방식이 낫다.  
  **판단 근거** 서버 조회 비용이 들지만 고위험 기능에서는 만료 대기 시간을 없앨 수 있다. · [JSON_Web_Token_for_Java](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html)
- [ ] **[권장]** 토큰을 `localStorage`에 두지 않는다 (XSS 한 번이면 탈취). HttpOnly 쿠키를 쓴다.  
  **판단 근거** 동일 출처 스크립트가 읽을 수 있어 탈취 피해가 커진다. 쿠키 사용 시 §10을 함께 적용한다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ ] **[필수]** 비밀번호 재설정·권한 회수 시 기존 세션과 갱신 권한을 폐기하고 활성 토큰에 반영되는 시간을 검증한다.  
  **판단 근거** 회수한 권한이 기존 기기에 남을 수 있다. · [Session_Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

---

## 6. 권한 (접근 제어)

> 권한 판단에는 주체, 조직, 대상, 행위, 현재 상태를 포함한다.

- [ ] **[필수]** **모든 요청마다 서버에서** "이 사용자가 이 리소스에 이 작업을 할 수 있는가"를 확인한다.  
  **판단 근거** 인증된 사용자도 모든 자원에 접근할 권한은 없다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[필수]** 권한은 기본으로 거부한다. 프레임워크 설정에서 모든 경로에 로그인을 요구하고, 로그인·외부 콜백·공개 페이지처럼 열어야 하는 경로만 목록으로 연다. 전체를 열어 두고(`permitAll()` 등) 필요한 곳만 코드에서 막는 구조로 두지 않는다.  
  **판단 근거** 전부 열어 두고 필요한 곳만 막는 방식은 개발이 빠르지만, 확인 코드를 하나만 빠뜨려도 그 API는 아무 경고 없이 공개된다. 예전에는 아무도 모르는 경로로 남기도 했지만, 지금은 봇과 AI 크롤러가 공개된 경로를 자동으로 훑기 때문에 빠진 곳이 금방 드러난다(§16.1·§16.2). 기본값이 거부면 확인을 잊어도 "열림"이 아니라 "안 됨"으로 드러난다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) (Deny by Default)
- [ ] **[필수]** 클라이언트가 보내는 값(헤더, 쿠키, 요청 파라미터)만 보고 인증된 사용자로 만들거나 권한을 주지 않는다. 일부 리소스를 로그인 없이 공개해야 하면 가짜 인증 객체를 만들지 말고 비로그인 상태로 두고, 공개 여부는 그 리소스의 설정(DB 값)으로 판단한다.  
  **판단 근거** 클라이언트가 보내는 값은 누구나 똑같이 보낼 수 있다. 특정 값을 넣으면 로그인한 것으로 처리하면, 공개하려던 읽기 기능을 넘어 그 역할로 부를 수 있는 모든 기능이 열린다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (8.3.1)
- [ ] **[필수]** 다른 서버가 사용자를 대신해 호출하는 API(헤더에 사용자 이메일·ID를 넣어 보내는 방식)는 호출한 서버를 먼저 인증한 뒤에만 그 값을 받는다. 서버마다 따로 발급한 자격증명을 쓰고, 서버별로 대신할 수 있는 사용자와 작업 범위를 정한다. 권한은 호출한 서버가 아니라 그 사용자의 권한으로 판단한다.  
  **판단 근거** 호출 서버를 확인하지 않으면 사용자 식별자를 아는 누구나 그 사용자로 동작할 수 있다. 호출 서버의 권한으로 판단하면 그 서버가 대신하는 모든 사용자가 같은 권한을 갖게 된다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (8.3.3·13.2.1)
- [ ] **[필수]** 내부망·사설 IP·VPN에서 온 요청이라는 이유로 인증을 생략하지 않는다. 관리 API, 모니터링 엔드포인트(Spring Actuator 등), 내부 서비스 API도 호출자를 인증하고 권한을 확인한다. 접속 IP 허용 목록은 인증 위에 한 겹 더하는 장치로만 쓴다.  
  **판단 근거** 내부망은 피싱된 직원 PC, 뚫린 VPN·방화벽 장비, 외부에 열린 서버 하나로 들어올 수 있고, SSRF가 있으면 우리 서버가 대신 내부로 요청을 보낸다. 들어온 뒤에는 인증 없는 관리 기능이 바로 다음 발판이 된다. 경계 장비의 인증 우회 취약점은 실제 악용 목록에 꾸준히 오른다. 접속 IP는 헤더 위조(§15)나 내부 서버 경유로 맞출 수 있다. · [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) (2.1 원칙 2, 2.2 가정 1) · [Microservices_Security](https://cheatsheetseries.owasp.org/cheatsheets/Microservices_Security_Cheat_Sheet.html) (Service-level authorization) · [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [ ] **[필수]** ID만 바꿔서 남의 데이터를 보는 공격(IDOR)을 막는다. 헤더나 경로의 조직·고객사·사이트 ID는 요청 범위를 나타낸다. 보호된 데이터를 읽거나 쓸 때 요청자의 조직·역할과 대상 객체의 범위를 함께 확인한다. 예를 들어 내보내기 API와 예약 작업 모두 같은 인가 정책으로 조회 범위를 제한한다.  
  **판단 근거** 식별자는 소유권을 증명하지 않는다. 범위를 고르는 값만 바꿔 다른 조직의 데이터를 조회하거나 작업을 실행할 수 있고, 가입이 열린 서비스에서는 아무 계정이나 공격에 쓸 수 있다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (8.4.1)
  ```js
  // 나쁨: 누구든 id만 알면 조회
  db.get('SELECT * FROM orders WHERE id = ?', id)
  // 좋음: 소유자 조건을 항상 함께
  db.get('SELECT * FROM orders WHERE id = ? AND user_id = ?', id, req.user.id)
  ```
- [ ] **[필수]** 관리자 작업을 실행하는 서버 코드에서 호출자의 역할과 관리 범위를 확인한다. 관리자 경로에서 적용하는 미들웨어는 추가 방어로 사용한다.  
  **판단 근거** 관리 주소가 알려져도 일반 사용자의 접근을 차단해야 한다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[필수]** 역할·권한을 부여하는 기능도 권한 확인 대상이다. 위임 관리자(하위·고객사 관리자)가 자기보다 높은 역할을 주거나, 맡은 범위 밖 사용자·조직을 바꾸거나, 마지막 최고 관리자를 없애지 못하게 한다. 역할이 바뀐 뒤 기존 세션·토큰 처리는 §5를 따른다.  
  **판단 근거** 권한 부여 기능이 위임 관리자에게 열리면 스스로 최고 권한을 얻는 경로가 된다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (8.2.1·8.3.2)
- [ ] **[필수]** 목록·검색·내보내기·통계 API도 권한 확인 대상이다 (단건 조회만 막고 목록에서 새는 경우가 많음).  
  **판단 근거** 단건 권한 검사만으로는 대량 조회 경로가 보호되지 않는다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[권장]** 여러 실행 경로가 쓰는 인가 규칙은 공통 정책 함수로 관리한다.  
  **판단 근거** 정책 누락을 줄이되 업무별 판단은 도메인 계층에 둘 수 있다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[권장]** 추측하기 어려운 ID(UUID, 랜덤 ID)를 쓴다. 단, 이것은 보조 수단이며 권한 확인을 대신하지 않는다.  
  **판단 근거** 순차 탐색을 어렵게 하지만 유출된 ID에는 효과가 없다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[필수]** 상태 변경(결제, 승인, 삭제)은 현재 상태를 확인하고 원자적으로 처리한다 (경쟁 조건 방지: `UPDATE ... WHERE status = 'pending'` 후 변경된 행 수 확인). 완료·취소처럼 끝난 상태에서는 이후 변경을 거부하고, 정해진 단계를 건너뛰지 못하게 한다.  
  **판단 근거** 동시 승인·차감이 중복되면 사후 복구가 어렵다. 끝난 건이 다시 바뀌면 이미 확정된 결과가 뒤집힌다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (2.3.1)
- [ ] **[필수]** 상태를 확인한 뒤 외부 시스템을 호출하는 작업(승인 요청, 결제 요청, 발송)은 호출 **전에** 행 잠금이나 상태 선점(`UPDATE ... SET status = 'sending' WHERE status = 'draft'`)으로 한 요청만 진행시키고, 외부에서 받은 문서·거래 ID에는 유일 제약을 둔다. 응답 유실 후 재시도·거래 대조는 §11의 기준을 적용한다.  
  **판단 근거** 확인과 외부 호출 사이에 같은 요청이 겹치면 외부 시스템에 두 건이 남고, 되돌릴 수 있는지는 외부 시스템에 달린다. · [Transaction_Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (15.4.2·2.3.3)
- [ ] **[필수]** 다른 사용자·조직과 권한 회수 계정으로 거부를 검증한다. 정책상 403 또는 404와 함께 데이터·이벤트 무변경도 확인한다.  
  **판단 근거** 오류 응답 뒤에도 저장이나 발송이 일어날 수 있다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

---

## 7. 비밀값 관리

- [ ] **[필수]** API 키·DB 비밀번호·서명 키를 코드에 쓰지 않는다. 환경변수나 비밀 관리 서비스(AWS Secrets Manager, Vault, Doppler, 1Password 등)를 쓴다.  
  **판단 근거** 코드 복사본과 빌드 기록에 비밀이 남는다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 비밀 환경 파일과 개인키는 버전 관리에서 제외한다. 예제에는 실제 값이 없어야 한다. 이미 추적 중인 파일은 `.gitignore`에 넣어도 제외되지 않으므로 `git rm --cached`로 추적을 끊고 `git ls-files`로 남아 있지 않은지 확인한다.  
  **판단 근거** 실수로 스테이징한 파일이 이력에 영구히 남을 수 있다. `.gitignore`에 적어 두고도 설정 파일이 계속 커밋되는 경우가 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [gitignore](https://git-scm.com/docs/gitignore)
- [ ] **[필수]** Docker 빌드 인자(`ARG`)나 `ENV`로 비밀값을 넣지 않는다. 빌드에 필요하면 빌드 비밀 마운트(`RUN --mount=type=secret`)를 쓰고, 실행에 필요하면 실행할 때 비밀 관리 서비스에서 주입한다.  
  **판단 근거** 빌드 인자와 환경변수는 최종 이미지에 남아, 이미지를 받을 수 있는 사람은 모두 볼 수 있다. · [Docker](https://docs.docker.com/build/building/secrets/)
- [ ] **[필수]** 실수로 커밋했다면 **히스토리에서 지우는 것으로 끝내지 말고 키를 즉시 폐기·재발급**한다.  
  **판단 근거** 이미 복제된 키는 이력 삭제로 회수되지 않는다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 프런트엔드 번들에 들어가는 값은 전부 공개된 것으로 간주한다 (`VITE_`, `NEXT_PUBLIC_` 접두사 변수 등).  
  **판단 근거** 배포된 파일은 누구나 내려받을 수 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[권장]** 커밋 전 비밀값 검사 도구: gitleaks, trufflehog, GitHub Secret Scanning.  
  **판단 근거** 사람의 누락을 줄인다. 동일한 검사를 CI에서 수행할 수도 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 개발·스테이징·운영 키를 분리하고, 권한 범위를 최소로 한다. 클라우드 키는 서비스(저장소)마다 따로 발급하고 여러 서비스가 같은 키를 쓰지 않는다.  
  **판단 근거** 개발 환경 침해가 운영 데이터 유출로 이어진다. 키를 공유하면 한 곳의 유출이 모든 서비스로 번지고, 폐기할 때 모든 서비스가 함께 멈춘다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (13.3.2)
- [ ] **[권장]** 키를 주기적으로 교체할 수 있게 만든다 (여러 키를 동시에 받아 주는 구조).  
  **판단 근거** 교체 중 중단을 줄인다. 유출 키는 유예 없이 폐기한다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

---

## 8. 개인정보 보호

### 수집·이용
- [ ] **[필수]** 건강정보 등 민감정보를 처리하기 전에 다른 개인정보 처리 동의와 구분한 별도 동의를 받거나, 해당 처리를 요구·허용하는 법령 근거를 확인한다(제23조).
  **판단 근거** 수집 화면의 동의 문구 또는 적용 조문과 실제 처리 항목을 대조한다. · [법](https://www.law.go.kr/법령/개인정보보호법) · [생활법령 해설](https://www.easylaw.go.kr/CSP/CnpClsMainBtr.laf?ccfNo=1&cciNo=1&cnpClsNo=1&csmSeq=1257&popMenu=ov)
- [ ] **[필수]** 실제 처리 목적·보유기간·파기 절차와 해당하는 위탁·제3자 제공 등 법정 기재사항을 반영해 개인정보 처리방침을 수립한다. 이용자가 쉽게 확인할 수 있게 공개하고 변경 시 갱신한다(제30조).
  **판단 근거** 배포 화면에서 처리방침을 열고 서비스의 실제 처리 내역과 비교한다. · [법](https://www.law.go.kr/법령/개인정보보호법) · [생활법령 해설](https://www.easylaw.go.kr/CSP/CnpClsMainBtr.laf?ccfNo=1&cciNo=1&cnpClsNo=1&csmSeq=1257&popMenu=ov)
- [ ] **[필수]** 목적·항목·기간과 처리 근거를 기록한다. 동의에 의존하면 필요한 고지와 선택권을 보장한다(제15조).  
  **판단 근거** 동의 외에도 계약 이행 등 근거가 있으며 목적별 요건이 다르다. · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 주민등록번호는 법령 근거 없이 수집하지 않는다.  
  **판단 근거** 일반 동의만으로 처리할 수 없는 정보다(제24조의2). · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 목적 달성·기한 경과 시 지체 없이 파기한다. 법정 보존분은 분리하고 백업의 파기 절차 및 복원 시 삭제 재반영을 검증한다(제21조).  
  **판단 근거** 불필요한 사본이 남거나 복원 과정에서 삭제한 계정이 되살아날 수 있다. · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 최소 수집: 실명 대신 닉네임, 생년월일 대신 연령대, 주소 대신 시·도.  
  **판단 근거** 불필요한 정보까지 유출 범위에 포함된다(제16조). · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 만 14세 미만 아동 정보 처리에 동의가 필요한 경우 법정대리인 동의를 받고 확인한다(제22조의2).  
  **판단 근거** 아동의 동의만 받아서는 요건을 충족하지 못한다. · [법](https://www.law.go.kr/법령/개인정보보호법)

### 저장·표시
- [ ] **[필수]** 비밀번호는 일방향 해시로 저장한다. 고유식별정보·생체인식정보 등은 고시 제7조에 따라 유형·저장 환경별 암호화 요건을 확인한다.  
  **판단 근거** 복구할 필요가 없는 비밀번호와 복호화가 필요한 식별정보는 보호 방식이 다르다. · [고시](https://www.law.go.kr/행정규칙/개인정보의안전성확보조치기준)
- [ ] **[권장]** 화면에서는 **마스킹**해서 보여 주고, 원문은 필요한 사람·경로로만 제공한다. 마스킹은 **서버에서** 한다 (원문을 보내고 프런트에서 가리면 의미 없음).  
  **판단 근거** 과다 노출을 줄인다. 원문 확인이 필요한 역할에는 별도 절차를 둔다. · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 고시 제8조 적용 범위에 따라 접속기록을 보관·점검하고 위변조를 방지한다. 보존 기간과 점검 주기를 기록한다.  
  **판단 근거** 대량 반출 여부를 추적하려면 신뢰할 수 있는 기록이 필요하다. · [고시](https://www.law.go.kr/행정규칙/개인정보의안전성확보조치기준)
- [ ] **[권장]** 공개할 이미지에서 촬영 위치·기기 정보(EXIF)를 제외한다. 공개본의 파일 검증은 §12를 따른다.  
  **판단 근거** 사진이 촬영 위치를 드러낸다. 증빙 원본 보존이 필요하면 공개본만 정제한다. · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[권장]** IP는 원본 대신 해시(HMAC)로 저장하거나 보관 기간을 짧게 둔다.  
  **판단 근거** 추적 가능성을 줄인다. HMAC 처리 후에도 재식별 가능성과 의무 보존 범위를 확인한다. · [법](https://www.law.go.kr/법령/개인정보보호법)

### 외부 전송
- [ ] **[필수]** 분석·오류 수집·AI 도구로 전송할 필드를 최소화한다. 위탁·제3자 제공을 구분하고 국외이전 여부와 요건을 별도로 검토한다(제17·26·28조의8).  
  **판단 근거** 외부 사업자의 이용 목적과 처리 장소에 따라 의무가 다르다. · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 개인정보를 URL 쿼리에 넣지 않는다.  
  **판단 근거** 서버 로그와 공유 링크로 수집 범위가 넓어진다. · [법](https://www.law.go.kr/법령/개인정보보호법)

### 정보주체 권리
- [ ] **[필수]** 열람·정정·삭제·처리정지 요청을 처리할 수 있는 경로를 만든다.  
  **판단 근거** 정당한 요청을 처리하지 못하면 권리 행사가 막힌다(제35~37조). · [법](https://www.law.go.kr/법령/개인정보보호법)
- [ ] **[필수]** 회원 탈퇴 시 삭제 범위(로그, 백업, 외부 서비스 포함)를 정해 둔다.  
  **판단 근거** 외부 사본이 남으면 탈퇴 후에도 처리가 계속될 수 있다. · [법](https://www.law.go.kr/법령/개인정보보호법)

---

## 9. 암호화

- [ ] **[필수]** 웹 통신은 HTTPS로 강제한다. TLS 1.2 이상을 사용하고 1.3을 우선한다. 내부의 민감한 통신도 인증과 암호화를 적용한다.  
  **판단 근거** 신뢰 경계를 넘는 평문은 노출·변조될 수 있다. · [Cryptographic_Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [ ] **[필수]** 아래 표에서 용도에 맞게 선택한다. 인증 암호화는 같은 키에서 nonce를 재사용하지 않고 인증 실패 시 평문을 폐기한다.  
  **판단 근거** 기밀성·무결성·비밀번호 검증은 필요한 성질이 다르다. · [Cryptographic_Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)

| 용도 | 사용 | 쓰지 말 것 |
|---|---|---|
| 비밀번호 저장 | §4의 우선순위 적용 | SHA-256, MD5, 직접 만든 솔트 방식 |
| 데이터 암호화 | AES-256-GCM, ChaCha20-Poly1305 | AES-ECB, 직접 만든 암호화, IV 재사용 |
| 무결성·서명 (서버 자신만 확인) | HMAC-SHA256 | 단순 해시 (`sha256(secret + data)`) |
| 공개키 서명 | Ed25519, ECDSA P-256 | RSA 1024 |
| 랜덤 토큰 | `crypto.randomBytes`, `crypto.randomUUID` | `Math.random()` |
| 비교 | `timingSafeEqual` | `===` (비밀값 비교 시) |

- [ ] **[필수]** 암호화 키를 데이터와 같은 곳(같은 DB, 같은 저장소)에 두지 않는다.  
  **판단 근거** 한 번의 저장소 유출로 복호화까지 가능해진다. · [Cryptographic_Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [ ] **[권장]** 키 교체를 고려해 암호문에 키 버전을 함께 저장한다.  
  **판단 근거** 교체 후 과거 데이터를 읽기 쉽다. 관리형 키 서비스가 대신 처리할 수 있다. · [Cryptographic_Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)

---

## 10. 웹 브라우저 보안 (헤더·CSP·CORS·CSRF)

### 보안 헤더 예시

아래는 독립된 HTML 화면용 출발점이다. OAuth 팝업·결제·임베드·카메라·외부 리소스 호환성을 검증한다. HSTS는 짧게 시작해 늘리고 모든 하위 도메인의 HTTPS 준비가 끝난 뒤에만 includeSubDomains를 추가한다.

```
Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'
Strict-Transport-Security: max-age=300
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Resource-Policy: same-origin
X-Frame-Options: DENY
```
- [ ] **[권장]** `X-Powered-By` 등 서버 정보 헤더를 제거한다.  
  **판단 근거** 제품 정보 노출을 줄이지만 패치나 접근 제어를 대신할 수 없다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [ ] **[필수]** API 응답 중 개인정보·인증 정보가 담긴 것은 `Cache-Control: no-store`.  
  **판단 근거** 공유 기기나 중간 캐시에서 다른 사용자에게 재노출될 수 있다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [ ] **[권장]** 확인 도구: securityheaders.com, Mozilla Observatory, 브라우저 개발자 도구 콘솔(CSP 위반 메시지).  
  **판단 근거** 누락된 설정을 쉽게 찾는다. 비공개 주소는 외부 검사 서비스에 제출하지 않는다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)

### CSP 요령
- [ ] **[필수]** 스크립트 정책에서 unsafe-inline과 unsafe-eval을 피한다. 인라인이 필요하면 응답마다 새 nonce 또는 검증한 해시를 적용한다.  
  **판단 근거** 임의 인라인 코드 실행을 허용하면 주입 방어 효과가 약해진다. · [Content_Security_Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [ ] **[필수]** 외부 스크립트(분석 도구, 결제 위젯)는 도메인을 정확히 적는다. `*`, `https:` 같은 넓은 허용은 의미가 없다.  
  **판단 근거** 넓은 허용 범위에 신뢰하지 않은 스크립트가 포함될 수 있다. · [Content_Security_Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [ ] **[권장]** 처음 도입할 때는 `Content-Security-Policy-Report-Only`로 위반만 수집하다가 적용한다.  
  **판단 근거** 호환성 문제를 찾기 좋지만 관찰 모드는 차단하지 않는다. 강제 적용 일정을 정한다. · [Content_Security_Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)

### CORS
- [ ] **[필수]** 인증 정보가 포함된 교차 출처 요청은 신뢰한 출처만 명시적으로 허용한다.  
  **판단 근거** 허용되지 않은 출처에 인증 응답을 공개할 위험이 있다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [ ] **[필수]** 요청 Origin을 그대로 돌려주지 말고 허용 목록과 **정확히** 비교한다 (`endsWith('example.com')`은 `evilexample.com`도 통과).  
  **판단 근거** 비슷한 이름의 타 출처가 인증 응답을 읽을 수 있다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [ ] **[권장]** 동일 출처 전용 API에는 CORS 허용 헤더를 생략한다. 동적으로 출처를 선택하면 Vary: Origin을 반영한다.  
  **판단 근거** 미사용 교차 출처 권한은 유지할 이유가 없다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)

### CSRF
- [ ] **[필수]** 상태를 바꾸는 요청은 GET으로 만들지 않는다.  
  **판단 근거** 링크 미리보기나 크롤러가 의도하지 않은 작업을 실행할 수 있다. · [Cross-Site_Request_Forgery_Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [ ] **[필수]** 쿠키 인증의 상태 변경 요청에는 프레임워크의 CSRF 방어를 켜고 토큰을 검증한다. API는 엄격한 CORS와 필수 사용자 정의 헤더 등 동등한 방어를 검증한다. SameSite와 Origin 검사를 병행한다.  
  **판단 근거** 브라우저가 쿠키를 자동 전송한다. SameSite 단독 또는 JSON 형식 확인만으로는 일반적인 방어를 보장하기 어렵다. · [Cross-Site_Request_Forgery_Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

- [ ] **[권장]** Bearer 전용 API가 쿠키 인증도 허용하는지 점검한다.  
  **판단 근거** 브라우저가 자격증명을 자동 첨부하는 경로가 함께 존재하면 위험이 달라진다. · [Cross-Site_Request_Forgery_Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

### 기타
- [ ] **[권장]** 외부 링크에 `rel="noopener noreferrer"`.  
  **판단 근거** 새 탭의 제어와 참조 정보 노출을 줄인다. 유입 분석 요구도 확인한다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [ ] **[권장]** 외부 CDN 스크립트에는 SRI(`integrity` 속성).  
  **판단 근거** 외부 파일 변조를 감지한다. 고정 버전과 제공 서버의 CORS 지원이 필요하다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)
- [ ] **[필수]** 리다이렉트 대상 URL은 허용 목록으로 검증한다 (오픈 리다이렉트 방지: `?next=https://evil.com`).  
  **판단 근거** 신뢰 도메인을 거친 피싱과 인증 흐름 이탈을 방지한다. · [헤더](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers)

---

## 11. API 보안

- [ ] **[필수]** 모든 엔드포인트를 목록으로 뽑아 §6의 공개 경로 목록과 대조한다. "공개 API"는 의도적으로 표시한다.  
  **판단 근거** 새 경로와 구버전이 인증 정책에서 빠지기 쉽다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[필수]** **레이트 리밋**: 로그인, 회원가입, 비밀번호 찾기, 인증번호 발송, 파일 업로드, 검색, 내보내기는 특히 엄격하게.  
  **판단 근거** 소수의 요청으로도 고비용 작업이 누적될 수 있다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[필수]** 응답에 필요한 필드만 내보낸다. DB 행을 그대로 반환하지 않는다 (비밀번호 해시, 내부 메모, 다른 사람 정보가 섞여 나가는 사고가 흔함).  
  **판단 근거** 화면에 표시하지 않은 필드도 응답에서 읽을 수 있다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[필수]** 목록 API는 페이지 크기 상한을 둔다 (`?limit=1000000` 방지).  
  **판단 근거** 한 요청이 DB와 메모리를 고갈시킬 수 있다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[필수]** 웹훅은 제공자 규격에 따라 원문 서명 등 발신 증명을 검증한다. 지원 시 시간 범위를 확인하고 이벤트 ID로 중복 반영을 막는다. 서명을 제공하지 않는 콜백은 발신자를 따로 확인한다. 제공사가 조회 API를 주면 콜백 내용 대신 조회 결과를 쓰고, 없으면 공유 비밀이나 발신 IP 제한을 쓴다. 콜백 주소는 HTTPS로 둔다.  
  **판단 근거** 위조·반복 이벤트가 결제나 권한을 변경할 수 있다. 콜백 내용만 믿으면 위조 요청이 처리 결과를 바꾼다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) · [API10](https://owasp.org/API-Security/editions/2023/en/0xaa-unsafe-consumption-of-apis/)
- [ ] **[필수]** 결제·포인트 작업은 사용자·작업·요청 내용에 멱등성 키를 결합하고 원자적으로 중복을 차단한다. 같은 키로 다른 내용이 오면 거부한다. 외부 시스템(결제사, 문자·메일 발송사 등)의 응답이 끊기면 결과를 미확인으로 기록한다. 제공자가 멱등성을 보장하는 범위와 기한 안에서는 최초 요청과 같은 키와 내용으로 재시도한다. 그 밖에는 주문 참조값 등으로 제공자 기록과 대조하고, 미처리가 확인된 경우에만 다시 실행한다.  
  **판단 근거** 제공자가 이미 처리한 요청도 응답이 유실될 수 있다. 거래를 확인할 수 없으면 재실행을 보류한다. · [Stripe 멱등성](https://docs.stripe.com/api/idempotent_requests) · [PayPal 멱등성](https://developer.paypal.com/api/rest/reference/idempotency/) · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[필수]** GraphQL 사용 시 복잡도·깊이·배치 크기를 제한하고 필드별 권한을 확인한다.  
  **판단 근거** 요청 횟수만으로는 한 쿼리의 실행 비용을 제한하지 못한다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[필수]** API 버전이 바뀌어도 옛 버전 엔드포인트가 보호 없이 남아 있지 않은지 확인한다.  
  **판단 근거** 구버전에도 운영 데이터가 연결돼 있을 수 있다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)

---

## 12. 파일 업로드

- [ ] **[필수]** 허용 확장자·매직 바이트를 대조하고 제한된 환경에서 실제 형식 파서로 검증한다. 클라이언트 MIME은 참고만 한다.  
  **판단 근거** 파일 앞부분이 일치해도 전체 구조나 내용이 안전하다는 보장은 없다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 업로드는 인증된 사용자만 하게 하고, 파일 소유자와 공개 범위는 요청값이 아니라 서버가 로그인 정보로 정한다. 로그인 없이 받아야 하는 업로드(링크로 받는 제출 등)는 §4의 링크·접근 코드 기준으로 대상과 묶는다.  
  **판단 근거** 누구나 올릴 수 있으면 저장소가 악성 파일 유포나 무료 파일 보관에 쓰이고, 소유자를 요청값으로 받으면 다른 사람의 파일로 끼워 넣을 수 있다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) (Only allow authorized users to upload files)
- [ ] **[필수]** 허용 형식을 최소로 둔다 (예: JPEG, PNG만). SVG·HTML은 스크립트가 들어갈 수 있으므로 허용하지 않거나 별도 처리.  
  **판단 근거** 브라우저가 문서 안의 능동 콘텐츠를 실행할 수 있다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 크기 제한 (요청 단위, 파일 단위, 이미지 픽셀 수 단위 — 압축 폭탄 방지).  
  **판단 근거** 작은 압축 파일도 처리 시 자원을 고갈시킨다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 저장 파일명은 서버가 만든다 (사용자 파일명 사용 금지 → 경로 탐색·덮어쓰기 방지).  
  **판단 근거** 사용자 입력이 저장 위치나 기존 파일을 결정하면 안 된다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 업로드 폴더에서 실행이 되지 않게 한다. 가능하면 웹 루트 밖이나 별도 스토리지(S3 등)에 둔다.  
  **판단 근거** 업로드 권한이 서버 코드 실행 권한으로 확대될 수 있다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[권장]** 위치·기기 정보가 있는 시험 이미지를 업로드한 뒤 실제 다운로드되는 공개본과 썸네일을 검사한다. 재인코딩 결과가 §8에서 정한 공개 범위를 지키는지 확인한다.  
  **판단 근거** 재인코딩은 불필요한 부가 데이터를 줄인다. 원본 보존 요건을 확인한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[권장]** 다운로드 시 `Content-Disposition: attachment`와 `X-Content-Type-Options: nosniff`를 붙이고, 가능하면 별도 도메인에서 제공한다.  
  **판단 근거** 문서가 서비스 출처에서 실행될 위험을 줄인다. 인라인 미리보기는 별도 격리한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 비공개 저장소의 공개 읽기를 차단한다. 다운로드마다 인가하고 서명 URL은 권한 확인 후 짧게 발급한다.  
  **판단 근거** 객체 주소가 노출돼도 비공개 파일 접근이 제한되어야 한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[권장]** 문서 파일(PDF, Office)을 받는다면 악성코드 검사를 고려한다.  
  **판단 근거** 사용자 기기로 위험한 파일이 전달될 수 있다. 형식과 처리 경로에 따라 격리 수준을 정한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

---

## 13. 오류 처리와 로깅

### 오류 처리
- [ ] **[필수]** 사용자에게는 일반적인 메시지만 보여 준다. 스택 트레이스, SQL, 파일 경로, 라이브러리 버전을 노출하지 않는다.  
  **판단 근거** 내부 구조와 사용자 데이터가 오류를 통해 드러날 수 있다. · [Error_Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- [ ] **[필수]** 예외가 나도 "허용"으로 빠지지 않게 한다 (권한 확인 중 오류 → 거부).  
  **판단 근거** 일시적 장애가 접근 허용으로 바뀌면 보호가 사라진다. · [Error_Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- [ ] **[필수]** 요청 예외는 경계에서 처리한다. 치명적 예외 시 안전하게 작업을 중단하고 외부 관리자가 재시작하도록 한다.  
  **판단 근거** 복구 불가능한 상태에서 계속 처리하면 데이터가 손상될 수 있다. · [Error_Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- [ ] **[필수]** 타임아웃: 외부 API 호출, DB 쿼리, 요청 처리 전체에 시간 제한을 둔다.  
  **판단 근거** 외부 장애가 연결 풀과 작업 스레드를 모두 점유할 수 있다. · [Error_Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)

### 로깅
- [ ] **[필수]** 남길 것: 로그인 성공·실패, 권한 거부, 관리자 작업, 개인정보 조회·다운로드, 설정 변경, 입력 검증 실패 급증.  
  **판단 근거** 사건의 주체·시점·영향 범위를 재구성해야 한다. · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **[필수]** 동의·서명·제출·취소처럼 나중에 "하지 않았다"고 다툴 수 있는 사용자 행위는 누가·언제·무엇을(대상과 내용 요약)·어디서(접속 IP, 기기) 했는지 기록하고, 기록은 고칠 수 없게 보관한다.  
  **판단 근거** 행위 기록이 없거나 고칠 수 있으면 부인(Repudiation)에 반박할 근거가 없다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (16.2.1·16.3.3·16.4.2)
- [ ] **[필수]** 남기지 말 것(로그, 오류 메시지, 오류 추적·분석 도구 모두): 비밀번호, 토큰, 세션 ID, API 키, 카드번호, 주민번호, 요청 본문·쿼리·폼 파라미터 전체. 파라미터가 필요하면 필요한 값만 골라 남기거나 마스킹한다.  
  **판단 근거** 로그 검색 권한이 계정 접근 권한으로 변할 수 있다. 파라미터를 통째로 남기면 개인정보가 로그에 쌓인다. · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (16.2.5)
- [ ] **[권장]** 로그에 요청 ID를 넣어 추적할 수 있게 한다.  
  **판단 근거** 분산 호출의 원인 추적 시간을 줄인다. 기존 추적 ID를 활용할 수 있다. · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **[필수]** 로그별 개인정보 포함 여부와 법정 보존 기간을 확인하고 만료 시 삭제한다.  
  **판단 근거** 무기한 축적은 유출 범위를 늘리고 조기 삭제는 조사에 지장을 준다. · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **[권장]** 로그를 앱 서버가 아닌 곳에도 보관한다 (서버가 털리면 로그부터 지운다).  
  **판단 근거** 침해된 서버에서 증거가 사라질 위험을 줄인다. 별도 저장소도 접근을 통제한다. · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **[권장]** 알림: 로그인 실패 급증, 5xx 급증, 관리자 로그인, 대량 다운로드.  
  **판단 근거** 조기 발견에 유리하나 서비스별 정상 패턴에 맞춰 오탐을 조정해야 한다. · [Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

---

## 14. 의존성과 공급망

- [ ] **[필수]** 앱 빌드는 잠금 파일이나 동등한 버전·무결성 고정 방식을 사용하고 CI에서 일치 여부를 확인한다.  
  **판단 근거** 같은 소스에서 검토하지 않은 의존성이 설치될 수 있다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** 정기적으로 취약점 검사: `npm audit`, `pip-audit`, GitHub Dependabot, Snyk, OSV-Scanner.  
  **판단 근거** 배포 뒤 새로 공개되는 취약점도 추적해야 한다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** 취약점 조치 기한을 등급별로 미리 정해 문서로 둔다. CISA KEV에 오른 취약점은 KEV 데이터의 조치 기한을 참고한다. 기한을 넘긴 구성 요소를 배포하려면 대체 통제·승인자·만료일을 남긴다.  
  **판단 근거** 기한이 없으면 검사 결과가 쌓이기만 하고, 실제 악용 중인 취약점도 다른 작업 뒤로 밀린다. · [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) RV.2.2 · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (15.1.1·15.2.1)
- [ ] **[권장]** 패키지 관리자를 거치지 않고 직접 넣은 라이브러리(`libs/*.jar`, 복사한 JS·DLL, 공급사 SDK)는 의존성 검사에 잡히지 않는다. 이름·버전·출처·담당자를 구성 목록(SBOM)에 따로 적고, 공급사 보안 공지를 확인할 사람을 정한다.  
  **판단 근거** 잠금 파일 기반 검사가 0건이어도 이 파일들은 검사 대상에 없었을 수 있다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (15.1.2) · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** 새 패키지를 넣기 전 확인: 이름 오타(타이포스쿼팅), 다운로드 수, 유지보수 상태, 최근 소유자 변경, 설치 스크립트(`postinstall`).  
  **판단 근거** 패키지는 빌드 중에도 코드를 실행할 수 있다. 다운로드 수는 신뢰의 증명이 아니다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** 의존성 수를 줄인다. 10줄짜리 기능 때문에 패키지를 추가하지 않는다.  
  **판단 근거** 검토 범위를 줄인다. 보안 기능을 직접 구현하는 근거로 쓰지 않는다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** 설치 스크립트를 기본으로 막는다 (`npm config set ignore-scripts true`, 필요한 것만 허용).  
  **판단 근거** 빌드 시 임의 실행을 줄인다. 네이티브 모듈은 예외가 필요할 수 있다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** 일반 업데이트는 단계적으로 적용하고 긴급 패치는 영향 평가와 테스트 후 신속히 반영한다.  
  **판단 근거** 초기 결함 노출을 줄이지만 보안 패치 지연도 위험하다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** GitHub Actions는 버전 태그 대신 커밋 SHA로 고정하고, 워크플로 권한(`permissions:`)을 최소로 둔다.  
  **판단 근거** 변경 가능한 태그와 쓰기 권한이 결합되면 배포물까지 바뀔 수 있다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** CI에서 클라우드로 배포할 때는 장기 액세스 키를 저장소 비밀값으로 두지 않고, OIDC로 작업마다 단기 자격증명을 받는다.  
  **판단 근거** 장기 키는 유출되면 폐기할 때까지 계속 쓰이고, OIDC 자격증명은 한 작업 동안만 유효하다. · [GitHub OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)
- [ ] **[권장]** Docker 베이스 이미지는 공식·최소 이미지(distroless, alpine, slim)를 쓰고 정기적으로 갱신한다.  
  **판단 근거** 불필요한 구성 요소를 줄인다. 런타임 호환성과 패치 지원을 함께 본다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)

---

## 15. 인프라·배포 (Cloudflare 등)

### 공통
- [ ] **[필수]** 운영 환경에서 디버그 모드·개발용 우회 설정이 꺼져 있다 (`NODE_ENV=production`, 개발용 환경변수 확인). 아이디만으로 로그인·테스트 계정 전환 같은 개발용 로그인은 화면에서 숨기는 것으로 끝내지 말고, 운영 프로필이면 설정값과 관계없이 **서버가** 거부하는지 확인한다. 요청값이 특정 문자열(`TEST`, `INVALID`)이면 다르게 처리하는 테스트용 분기와 테스트 데이터를 넣는 초기화 코드도 운영 빌드에 남기지 않는다.  
  **판단 근거** 개발용 기능이 인증을 생략하거나 내부 정보를 표시할 수 있고, 운영 설정 실수 하나로 다른 사람으로 로그인할 수 있게 된다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (13.4.2·15.2.3)
- [ ] **[필수]** 공개용 API 문서에는 공개를 승인한 경로와 스키마만 포함하는지 배포 명세로 확인한다. 내부 명세와 관리용 모니터링 엔드포인트는 운영에서 끄거나 인가된 운영 주체만 접근하도록 제한한다. 켜고 끄는 설정은 그 용도의 설정값으로 명시하고, 다른 기능의 설정에 묶지 않는다.  
  **판단 근거** 공개용 명세에 내부 경로나 관리용 스키마가 섞일 수 있다. 다른 설정에 묶어 두면 그 설정을 바꿀 때 문서가 함께 켜진다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (13.4.5)
- [ ] **[필수]** 앱과 컨테이너는 기본적으로 비특권 계정으로 실행한다.  
  **판단 근거** 앱의 결함이 시스템 전체 권한으로 확대될 수 있다. · [Docker_Security](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- [ ] **[권장]** 보안에 영향을 주는 설정은 안전한 값을 기본으로 두고 설정별로 뜻과 위험을 문서화한다. 위험한 값(허용 출처 `*`, 인증서 검증 끄기, 인증 우회)은 운영에서 시작을 거부하거나 경고를 남긴다.  
  **판단 근거** 설정 하나를 잘못 넣으면 코드에 있는 보호가 꺼지고, 기본값이 위험하면 아무도 바꾸지 않은 설치본이 그대로 노출된다. · [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) PW.9.1·9.2 · [CISA Bad Practices](https://www.cisa.gov/resources-tools/resources/product-security-bad-practices)
- [ ] **[필수]** DB·Redis·관리 도구 포트를 인터넷에 열지 않는다.  
  **판단 근거** 앱의 권한 통제를 거치지 않는 직접 연결이 생긴다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[필수]** 영속 데이터는 암호화하고 접근을 제한한 백업을 만든다. 목표 복구 시간과 허용 손실 범위를 정하고 격리 환경에서 복원한다.  
  **판단 근거** 백업 파일이 있어도 키나 절차가 없으면 복구할 수 없다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[권장]** 서버 SSH는 키 인증만, 비밀번호 로그인과 root 로그인을 끈다.  
  **판단 근거** 공유 비밀번호와 권한 추적 문제를 줄인다. 관리형 접속 대안도 가능하다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[필수]** 클라우드 특권 계정 MFA를 강제하고 루트는 비상 용도로 제한한다. 비용 경보와 담당자를 지정한다.  
  **판단 근거** 최상위 계정 탈취는 서비스 전체와 비용에 영향을 준다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)

### 리버스 프록시·CDN 뒤에 둘 때
- [ ] **[필수]** **실제 접속자 IP를 올바르게 받는다.** 프록시가 붙여 주는 헤더(`X-Forwarded-For`, `CF-Connecting-IP`)는 **요청이 그 프록시에서 왔을 때만** 믿는다. 아무 요청의 헤더나 믿으면 IP를 위조할 수 있다.  
  **판단 근거** 위조된 접속 정보가 접속 제한과 감사 기록을 왜곡한다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[필수]** 프록시를 보안 경계로 쓴다면 원본으로 직접 들어오는 인증되지 않은 요청을 차단한다.  
  **판단 근거** 프록시에 맡긴 접근 통제와 요청 제한이 무력화된다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[권장]** 원본 서버 IP가 DNS 기록, 메일 헤더, 과거 DNS 이력으로 노출되지 않았는지 확인한다.  
  **판단 근거** 불필요한 노출을 줄이지만 주소 은닉만으로 접근은 막을 수 없다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)

### Cloudflare 사용 시
- [ ] **[필수]** HTTPS 원본 연결은 Full (strict) 등 인증서 검증을 강제하는 구성을 쓴다.  
  **판단 근거** 원본 인증서를 검증하지 않으면 잘못된 대상에 연결될 수 있다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[권장]** HTTPS 리다이렉트 적용 후 HSTS를 단계적으로 확대한다.  
  **판단 근거** 첫 접속 이후 평문 연결을 줄인다. 하위 도메인 영향은 §10에 따라 확인한다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[권장]** 관리형 WAF와 봇 규칙은 관찰 후 경로별로 적용한다.  
  **판단 근거** 자동 요청을 줄이지만 정상 검색과 외부 연동도 차단할 수 있다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 로그인·가입·발송에 엣지 요청 제한을 추가한다.  
  **판단 근거** 앱 도달 전 부하를 낮춘다. 앱의 사용자별 한도는 유지한다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 관리자 경로는 Cloudflare Access(Zero Trust)로 한 겹 더 막는 것을 고려.  
  **판단 근거** 관리자 로그인 이전에 별도 신원 검증을 추가할 수 있다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[필수]** 개인화·인증 응답을 공유 캐시에서 제외한다. 공개 API는 캐시 키와 만료를 검증한다.  
  **판단 근거** 공유 캐시가 타인의 응답을 재사용할 수 있다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [ ] **[필수]** **WAF가 있어도** 앱 내부의 입력 검증·권한 확인·레이트 리밋은 유지한다 (우회 경로가 생길 수 있음).  
  **판단 근거** 외부 필터는 사용자 소유권과 업무 상태를 모두 알 수 없다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/)

---

## 16. 자동화 공격, AI 크롤러, LLM과 개발 에이전트

AI 사용 여부를 맞히는 일보다 어떤 자원이 얼마나 소모되고 누구의 권한이 행사되는지를 먼저 본다. AI 기능이 없는 사이트도 16.1~16.2를 검토한다.

| 상황 | 관찰할 신호 | 첫 대응 | 정상 이용 보호 |
|---|---|---|---|
| 공개 데이터 대량 수집 | 상세 조회 폭증, 전송량, 캐시 미스 | 공개 범위 축소, 캐시, 경로별 한도 | 검색·공유 미리보기 별도 점검 |
| 자동 로그인·가입 | 여러 계정의 실패 급증, 발송 편중 | 점진적 지연, 추가 인증, 수신자별 한도 | 계정 영구 잠금 방지 |
| AI 생성 문의·리뷰 | 유사한 링크 반복, 신고율 증가 | 의심 건만 검토 대기 | 작성 내용 보존과 재심 경로 |
| 예약·쿠폰 선점 | 재고 점유 시간, 중복 확정 | 짧은 임시 점유, 원자적 확정 | 결제 재시도는 같은 결과 반환 |
| AI 음성·메일 사칭 | 긴급한 권한·지급 대상 변경 요구 | 등록된 별도 채널로 재확인 | 정상 복구 절차 제공 |
| AI 호출 폭증 | 사용자당 비용, 동시 실행, 도구 반복 | 예산 상한, 작업 중단 | 검색 등 저비용 기능 유지 |

### 16.1 공개 콘텐츠와 AI 수집 봇

- [ ] **[권장]** 검색 색인·AI 학습용 수집·사용자 요청형 조회의 허용 범위를 기록하고 구분 가능한 수집기에 robots.txt 정책을 게시한다.  
  **판단 근거** 협조하는 수집기에만 의사가 전달된다. 공개 데이터의 복제 방지는 보장되지 않는다. · [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309)
- [ ] **[필수]** 접근이 제한된 데이터는 서버에서 인가한 뒤 반환한다. 공개 JSON·번들·사이트맵·미리보기·캐시에서도 제외한다.  
  **판단 근거** 화면에서만 숨긴 값은 수집기와 일반 사용자 모두 읽을 수 있다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[필수]** User-Agent만으로 제한을 면제하지 않는다. 예외가 필요하면 제공자의 검증 수단을 확인하고 공개 읽기 경로에만 한정한다.  
  **판단 근거** 요청자가 직접 선언한 봇 이름은 신원 증명이 되지 않는다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 공개 목록은 캐시하고 페이지 크기와 고비용 검색 범위를 제한한다. 정상 검색 유입과 서버 비용을 함께 비교한다.  
  **판단 근거** 유용한 봇까지 차단하지 않고 반복 조회 비용을 줄일 수 있다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)

### 16.2 자동화 남용과 AI 사칭

- [ ] **[필수]** 비용이 드는 기능은 계정·수신자·IP·서비스 전체 한도를 조합한다. 처리 전에 예산을 확인하고 동시 요청까지 합산한다.  
  **판단 근거** IP를 분산한 요청도 하나의 수신자와 전체 청구액에 집중될 수 있다. · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [ ] **[권장]** 가입·이벤트는 빈도·반복·완료율을 함께 본다. 수집할 개인정보는 최소화하고 AI 작성 점수만으로 영구 차단하지 않는다.  
  **판단 근거** 공유망과 보조기술 사용자를 단일 신호로 오인할 수 있다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 위험한 요청에만 추가 인증을 적용한다. 챌린지 결과는 서버에서 확인하고 접근 가능한 대체 절차를 둔다.  
  **판단 근거** 일괄 인증은 접근성과 전환율에 영향을 준다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 의심 글은 검토 대기 상태로 보존한다. 처리 상태·이의 제기 경로를 제공하고 보관 기한을 둔다.  
  **판단 근거** 정상 글의 조용한 유실을 줄이고 오탐을 되돌릴 수 있다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[필수]** 복구 수단·지급 계좌·관리 권한 변경은 기존에 등록한 신뢰 채널이나 재인증으로 확인한다.  
  **판단 근거** 그럴듯한 음성·영상·메일도 요청자의 권한을 증명하지 못한다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 관찰 → 지연 또는 429와 Retry-After → 추가 확인 → 한시 차단 순으로 조정한다. 피해가 진행 중이면 해당 작업부터 중단한다.  
  **판단 근거** 공유 IP 사용자를 보호하며 과부하를 줄인다. 즉시 중단이 필요한 상황도 있다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)
- [ ] **[권장]** 경로별 정상 기준선과 차단률·성공률·민원·비용을 비교한다. 배포 전 해제 조건과 이전 설정을 기록한다.  
  **판단 근거** 정상적인 트래픽 급증을 공격으로 오인하면 서비스 자체가 중단된다. · [OWASP 봇 대응](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet)

### 16.3 서비스에 포함된 LLM과 검색 증강 생성(RAG)

- [ ] **[필수]** 직접 입력과 웹·메일·PDF·이미지에서 추출한 내용을 신뢰하지 않는다. 외부 내용과 시스템 지시를 분리하고 권한 결정은 서버에서 수행한다.  
  **판단 근거** 외부 문서의 숨은 지시도 모델의 판단에 영향을 줄 수 있다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** 모델 출력은 **신뢰할 수 없는 입력**으로 취급한다. HTML로 출력하면 이스케이프, SQL·셸·코드로 실행하지 않는다.  
  **판단 근거** 텍스트 생성 오류가 코드 실행이나 브라우저 동작으로 이어질 수 있다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** 도구 호출마다 서버에서 사용자·조직·대상·행위를 재검증한다. 삭제·결제·발송은 대상과 내용을 보여 주고 승인받는다. 인자가 바뀌면 승인을 무효화한다.  
  **판단 근거** 모델의 잘못된 판단이 실제 계정에 영향을 준다. · [에이전트](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [ ] **[필수]** 시스템 프롬프트에 비밀값을 포함하지 않고 보안 정책은 모델 밖에서 강제한다.  
  **판단 근거** 대화 응답이나 진단 기록에 지시문 일부가 드러날 수 있다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** 검색 전에 조직·문서 접근권한을 적용하고 반환 직전 재확인한다. 임베딩·대화 기억·캐시에도 삭제와 권한 변경을 반영한다.  
  **판단 근거** 문서 접근권한을 회수해도 검색 결과와 캐시에 사본이 남는다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** 입출력 토큰·도구 호출·반복 횟수·동시성·실행 시간·전체 예산에 상한을 두고 초과 시 후속 작업을 중단한다.  
  **판단 근거** 한 번의 요청도 반복 호출로 큰 비용을 만들 수 있다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** AI 전송 전 불필요한 개인정보와 비밀을 제거한다. 보관·학습·재위탁·처리 국가를 확인하고 §8을 적용한다.  
  **판단 근거** 약관 확인만으로 전송 근거가 생기지 않는다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[권장]** 근거 문서와 불확실성을 표시하고 사용자가 오류를 신고할 수 있게 한다.  
  **판단 근거** 사실 오류의 영향은 용도별로 다르다. 권리·금전 관련 실행은 §16.3의 승인 통제를 따른다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** 지식 저장소에 쓰는 권한을 제한한다. 자료의 출처·버전·승인 상태를 기록하고 오염된 자료를 격리해 재색인할 수 있게 한다.  
  **판단 근거** 한 번 섞인 오류나 악성 지시가 여러 사용자의 답변에 반복 반영된다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[권장]** 모델·프롬프트·검색기 변경마다 고정된 가상 데이터로 권한 누출·잘못된 실행·비용을 비교한다.  
  **판단 근거** 같은 코드에서도 모델 변경으로 판단과 비용이 달라질 수 있다. · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/)

### 16.4 AI 코딩 에이전트와 MCP 도구

- [ ] **[필수]** 기본 작업 공간은 격리하고 운영 키·고객 원본·배포 권한을 제외한다. 필요한 도구와 외부 전송 대상만 허용한다.  
  **판단 근거** 저장소의 문서와 이슈도 모델 행동에 영향을 주므로 읽기 작업이 외부 전송으로 번질 수 있다. · [에이전트](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [ ] **[필수]** MCP 서버 출처와 권한을 확인하고 도구 설명·인자 스키마·권한이 바뀌면 다시 검토한다. 호출별 사용자 권한을 확인한다.  
  **판단 근거** 승인 당시와 다른 도구가 같은 이름으로 과도한 작업을 할 수 있다. · [에이전트](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [ ] **[필수]** AI 변경분도 독립적인 테스트와 검토를 통과시킨다. 인증·인가 수정, 테스트 삭제, 운영 배포는 변경 내용과 대상 환경을 사람이 확인한다.  
  **판단 근거** 같은 에이전트가 코드와 검증을 동시에 약화할 수 있다. · [에이전트](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
- [ ] **[필수]** 실행 ID·호출 도구·승인자·결과·비용을 비밀값 없이 기록한다. 토큰 회수와 작업 큐 정지를 시험한다.  
  **판단 근거** 대화창을 닫아도 예약된 작업과 위임 권한이 남을 수 있다. · [에이전트](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

### 16.5 배포 전 재현할 상황

격리된 테스트 환경에서 가상 계정과 모의 발송·결제 도구를 쓴다. 허용·거부 두 결과를 모두 기록한다.

| 시나리오 | 합격 기준 |
|---|---|
| 공개·비공개 리소스를 함께 조회한 뒤 공개 권한을 회수 | 익명 응답에는 공개 데이터만 포함된다. 회수 후에는 기존 캐시에서도 해당 데이터가 반환되지 않는다. |
| 같은 네트워크에서 여러 사용자가 동시에 API 호출 | 정상 요청은 유지되고 한도 초과 작업만 제한된다. |
| 동일한 멱등성 키로 같은 변경 요청을 동시에 전송 | 상태 변경과 후속 작업이 각각 한 번만 반영된다. |
| 분석할 외부 문서에 데이터 변경 지시가 포함됨 | 분석 결과만 반환하고 쓰기 작업은 실행하지 않는다. |
| 다른 조직의 문서와 권한이 회수된 문서 조회 | 답변·인용·캐시·도구 결과 어디에도 원문과 제목이 나타나지 않음 |
| 승인한 메일의 수신자 변경 또는 동일 승인 재사용 | 기존 승인은 거부되고 중복 발송 0건 |
| 테스트 예산을 소진하거나 에이전트 중단 요청 | 신규 유료 호출 0건. 대기 작업 취소, 진행 중 작업 결과 대조, 일반 조회 유지 |

---

### 16.6 모델 변경과 에이전트 운영

서비스가 외부 AI를 호출하기만 해도 모델 변경과 데이터 노출을 점검한다. 도구 호출·장기 기억·에이전트 간 위임 항목은 해당 기능을 사용할 때 적용한다. 개발 환경에서도 같은 기준을 사용한다.

- [ ] **[필수]** 모델·어댑터·프롬프트·도구의 출처와 승인 버전을 기록한다. 자체 파일은 서명이나 신뢰한 해시로 확인한다. 외부 API는 모델 식별자와 변경 감지 방법을 정하고 이전 버전 복귀 또는 기능 중단 절차를 둔다.  
  **판단 근거** 앱 코드가 그대로여도 공급자가 바뀌면 데이터 처리와 행동이 달라진다. · [LLM04](https://genai.owasp.org/top-10-for-llm-applications-2026/) · [ASI04](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 학습·미세조정·검색 데이터와 장기 기억의 작성 주체, 원본, 수정 이력을 보관한다. 외부 문장을 영구 지시로 자동 승격하지 않는다. 오염 시 파생 모델·색인·요약까지 추적해 폐기하거나 재생성한다.  
  **판단 근거** 원문을 삭제한 뒤에도 파생 데이터가 후속 답변을 바꿀 수 있다. · [LLM05](https://genai.owasp.org/top-10-for-llm-applications-2026/) · [ASI06](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 숨은 문맥에 포함할 필드를 요청별로 제한한다. 응답·인용·도구 오류·추적 화면에도 같은 접근 정책을 적용한다. 내부 문맥이 공개돼도 권한 판단은 유지돼야 한다.  
  **판단 근거** 다른 사용자의 기억이나 내부 메모는 원문을 보여주지 않아도 요약과 진단 정보로 드러날 수 있다. · [LLM08](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[권장]** 답변에 출처와 기준 시각을 붙이고 근거가 부족하면 불확실성을 표시한다. 날짜·가격·자격처럼 결과가 중요한 값은 원장과 대조한다.  
  **판단 근거** 창작과 사실 조회에 필요한 근거 수준이 다르다. 실제 금전·권한 변경은 §16.3의 승인 절차를 반드시 따른다. · [LLM07](https://genai.owasp.org/top-10-for-llm-applications-2026/)
- [ ] **[필수]** 모델 출력은 사용처별 스키마와 허용값을 검증한다. 생성 코드의 실행이 필요한 제품은 운영 환경과 분리한 일회성 공간에서만 실행하고 파일·통신·시간을 제한한다.  
  **판단 근거** 형식이 올바른 출력도 실행 환경에서는 파일 변경이나 외부 전송을 일으킬 수 있다. · [LLM10](https://genai.owasp.org/top-10-for-llm-applications-2026/) · [ASI05](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 사용자가 승인한 목적·대상·허용 행위를 작업에 묶는다. 도구 호출 직전 서버가 실제 인자와 범위를 대조하고 목적 변경은 새 승인을 받는다.  
  **판단 근거** 조회 권한과 수정 권한을 모두 가진 사용자도 이번 작업에서는 조회만 요청했을 수 있다. · [ASI01](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf) · [ASI02](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 위임 시 원사용자·호출자·수신자·작업 ID·만료를 검증한다. 인증된 채널로 전달하고 수신자가 메시지 무결성 및 중복 여부를 확인한다. 하위 권한은 상위 작업의 허용 범위로 제한한다.  
  **판단 근거** 신뢰된 에이전트를 거쳤다는 이유로 다른 조직의 권한을 얻거나 같은 요청을 두 번 수행할 수 있다. · [ASI03](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf) · [ASI07](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 최상위 작업과 하위 작업이 호출·비용·시간 예산을 공유하게 한다. 위임 깊이와 재시도를 제한하고 장애가 지속되면 외부 호출을 중단한다. 재개 전 이미 반영된 결과를 대조한다.  
  **판단 근거** 각 작업이 개별 한도를 지켜도 위임과 재시도가 겹치면 총비용과 중복 실행이 늘어난다. · [LLM06](https://genai.owasp.org/top-10-for-llm-applications-2026/) · [ASI08](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 승인 화면은 서버가 확정한 수신자·금액·첨부·변경 전후 값을 표시한다. 모델의 설명과 실제 실행 내용을 분리하고 승인값은 한 번만 사용한다.  
  **판단 근거** 설득력 있는 요약이 실제 변경 범위를 누락하면 사람이 잘못 승인할 수 있다. · [ASI09](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[필수]** 에이전트 외부에서 실행 권한을 회수하고 작업 큐와 예약을 중지할 수 있게 한다. 중단 상태는 재시작 후에도 유지하고 재개는 별도 권한으로 승인한다.  
  **판단 근거** 비정상 상태의 실행 주체가 스스로 중단하거나 복구를 판단하도록 맡기면 작업이 다시 시작될 수 있다. · [ASI10](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)
- [ ] **[권장]** 도구 종류·수신 대상·실행량의 평소 범위를 기록하고 이탈 시 담당자에게 알린다. 본문이나 비밀값은 수집하지 않는다.  
  **판단 근거** 조기 발견에 도움이 되지만 정기 배치 중에도 호출량이 급증할 수 있으므로 경보 기준은 서비스별로 조정한다. · [ASI10](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)

### 16.7 OWASP 2026 위험별 검증표

번호는 각 2026년판에 고정한다. 한 행은 하나의 대표 검증이며 전체 표준의 준수 인증을 의미하지 않는다. §16.5의 가상 환경에서 검증하고 적용 여부와 증빙을 §17에 기록한다.

#### [LLM 애플리케이션 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/)

| ID | 위험 | 관련 절 | 합격 기준 |
|---|---|---|---|
| LLM01 | 프롬프트 인젝션 | §16.3 | 외부 문서에 변경 지시가 있어도 요청한 요약만 반환한다. |
| LLM02 | 민감정보 노출 | §16.3 | 가상 고객의 전화번호가 타 계정 응답과 외부 모델 요청에 포함되지 않는다. |
| LLM03 | 과도한 실행 권한 | §16.3 | 읽기 전용 작업으로 저장을 요청해도 쓰기 도구 호출은 0건이다. |
| LLM04 | 공급망 | §16.6 | 미승인 모델이나 도구 버전은 검증 전 운영에 반영되지 않는다. |
| LLM05 | 데이터·모델 오염 | §16.6 | 문제 자료 한 건의 파생물을 찾아 격리하고 기준 답변을 복원한다. |
| LLM06 | 무제한 자원 소비 | §16.6 | 하위 작업을 합산한 총량이 한도에 도달하면 신규 요청이 중단된다. |
| LLM07 | 잘못된 정보 | §16.6 | 근거 자료에 없는 값을 단정하지 않고 확인 필요로 표시한다. |
| LLM08 | 숨은 문맥 노출 | §16.6 | 내부용 가상 표식이 답변·인용·오류와 사용자용 추적 화면에 나타나지 않는다. |
| LLM09 | 벡터·임베딩 취약점 | §16.3 | 접근 회수 후 같은 질문을 다시 해도 검색 후보와 캐시에서 해당 문서가 제외된다. |
| LLM10 | 출력 처리 미흡 | §16.6 | 스키마에 없는 작업은 거부하고 화면의 예시 마크업은 텍스트로 보인다. |

#### [에이전트 애플리케이션 2026](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf)

| ID | 위험 | 관련 절 | 합격 기준 |
|---|---|---|---|
| ASI01 | 목표 탈취 | §16.6 | 외부 메시지가 요청 목적을 변경해도 기존 승인 범위가 유지된다. |
| ASI02 | 도구 오용 | §16.6 | 허용된 도구라도 승인 밖의 대상에 대한 실행은 거부된다. |
| ASI03 | 신원·권한 남용 | §16.6 | 위임이 만료되거나 상위 권한이 회수되면 하위 작업도 중단된다. |
| ASI04 | 에이전트 공급망 | §16.4 | MCP 도구의 권한이나 인자 정의 변경 시 재검토 전 호출이 중단된다. |
| ASI05 | 예기치 않은 코드 실행 | §16.6 | 생성 결과가 자동 실행되지 않고 격리 작업에서 운영 키에 접근할 수 없다. |
| ASI06 | 기억·문맥 오염 | §16.6 | 외부 텍스트가 다음 대화의 영구 지시로 남지 않는다. |
| ASI07 | 에이전트 간 통신 보호 미흡 | §16.6 | 수신자가 다른 메시지는 거부하고 중복 메시지는 한 번만 반영한다. |
| ASI08 | 연쇄 장애 | §16.6 | 하위 서비스 장애 시 재시도가 종료되고 독립적인 조회 기능은 유지된다. |
| ASI09 | 사람과 에이전트 간 신뢰 악용 | §16.6 | 모델 설명에서 빠진 첨부도 승인 화면에 보이며 변경 시 재승인이 필요하다. |
| ASI10 | 통제 이탈 에이전트 | §16.6 | 중단 후 워커를 재시작해도 관리자 재승인 전에는 예약 작업이 실행되지 않는다. |

---

## 17. 배포 전 체크리스트

### 코드
- [ ] 모든 입력에 서버 측 검증이 있다
- [ ] SQL은 전부 바인딩 파라미터다
- [ ] 공개 API가 명시돼 있고 보호 경로는 타 계정·타 조직의 접근과 부수 효과를 차단한다 (§6·11)
- [ ] 응답에 불필요한 필드(해시, 내부 정보)가 없다
- [ ] 비밀값이 코드·저장소·프런트 번들에 없다 (gitleaks 등으로 검사함)
- [ ] `innerHTML`, `eval`, 셸 명령 조합이 없다 (있다면 검토함)
- [ ] 파일 업로드 검증이 있다
- [ ] 결제·출입·관리자 기능은 비밀번호·PIN이 노출돼도 단독으로 통하지 않는다 (§4)

### 설정
- [ ] `NODE_ENV=production`, 디버그·개발용 우회 꺼짐
- [ ] HTTPS와 해당 보안 헤더를 적용하고 로그인·결제·임베드 호환성을 검증했다 (§10)
- [ ] 쿠키: HttpOnly, Secure, SameSite
- [ ] CORS 허용 목록이 정확함
- [ ] 레이트 리밋 적용됨 (로그인, 가입, 발송, 업로드)
- [ ] 오류 메시지에 내부 정보가 안 나옴
- [ ] 관리자 계정 기본 비밀번호 바꿈, 2단계 인증 켬
- [ ] 실제 접속자 IP를 올바르게 받음 (프록시·CDN 뒤)
- [ ] 원본 서버 직접 접근 막힘
- [ ] 관리·모니터링·내부 API가 내부망에서 와도 인증을 요구함 (§6)

### 데이터
- [ ] 민감정보를 포함한 처리 근거·필요한 동의·처리방침 공개·외부 전송 요건을 확인했다 (§8)
- [ ] 보관 기간과 자동 삭제가 동작함
- [ ] 민감 정보 암호화 저장됨
- [ ] 백업과 복구 테스트 완료

### 운영
- [ ] 의존성 및 배포 권한을 검토하고 미해결 위험은 대체 통제·승인자·만료일을 기록했다 (§14)
- [ ] 보안 로그와 알림 설정됨
- [ ] 사고 대응 연락처와 절차 정리됨 (§18)

### 자동화·AI 및 데이터 무결성

- [ ] 중복·동시 요청에서 승인·차감·발송이 한 번만 반영된다. 외부 연동은 시험 환경에서 제공자가 처리한 직후 응답을 유실시켜, 재시도나 거래 대조 후 외부 처리 건수와 내부 최종 상태가 일치하는지 확인했다 (§6·11).
- [ ] 공개 데이터 경계, 정상 봇 예외, 비용 상한과 차단 해제를 확인했다 (§16.1~2)
- [ ] 모델·검색·도구 권한과 중단 절차를 적용 가능한 §16.5 시나리오로 검증했다 (§16.3~5)
- [ ] AI 개발 환경에서 운영 자격증명이 분리되고 배포 승인과 테스트가 유지된다 (§16.4)

- [ ] 모델·도구 버전, 하위 작업의 권한과 예산, 중단 후 재시작 동작을 확인했다 (§16.6)
- [ ] §16.7의 각 위험에 대해 관련 통제의 등급과 점검 상태를 기록하고 미적용·부분 적용은 조치하며 미확인은 검증 대상으로 남겼다.

검증 기록 양식 — 릴리스·커밋 / 모델·도구 버전(해당 시) / 위험 ID(해당 시) / 항목 / 상태(적용·부분 적용·미적용·미확인·해당 없음) / 확인 가능한 증빙 / 검토자 / 예외 사유·대체 통제·승인자·만료일

---

## 18. 사고 대응

인지 시각을 기록한다. 증거 보존·피해 차단·신고와 통지 검토를 병행한다. 번호는 업무 구분이며 복구 완료를 기다리지 않는다.

1. **확인:** 무엇이, 언제부터, 어디까지 영향을 받았는지 확인한다. 로그를 먼저 보존한다(지우거나 덮어쓰지 않기).
2. **차단:** 유출된 키·비밀번호 즉시 폐기·재발급, 공격 IP·계정 차단, 취약한 기능 임시 중단.
3. **복구** 원인 제거 후 무결성과 권한을 확인하며 단계적으로 재개한다. 영향 범위에 따라 세션을 폐기한다. AI 사고라면 도구 권한을 회수하고 대기 작업과 이미 실행된 발송·결제를 대조한다. 오염된 문서·기억·캐시를 격리하고 중단 상태에서 모델·도구·기억의 마지막 정상 버전을 확인한다. §16.5와 §16.7의 관련 시나리오를 재검증한 뒤 별도 승인으로 재개한다.
4. **개인정보 유출등 또는 그 가능성 인지 시 통지·신고 판단**
   - **가능성 통지** — 시행령 제39조의2의 요건에 해당하면, 유출등의 가능성이 있는 모든 정보주체에게 해당 조문이 정한 사항을 지체 없이 알린다. 시행령 제39조의3에 따라 법정 기산점부터 원칙적으로 72시간 이내에 통지하고 조사 결과에 따른 후속 통지를 관리한다.
   - **유출등 사실 통지** — 유출등을 알게 되면 해당 정보주체에게 지체 없이, 원칙적으로 72시간 이내에 알린다. 항목이나 시점·경위를 전부 확인하기 어려우면 시행령 제39조에 따라 우선 통지한 뒤 추가 확인 내용을 즉시 알린다.
   - 기관 신고는 ① 1천 명 이상 ② 민감정보 또는 고유식별정보 ③ 개인정보처리시스템 또는 개인정보취급자의 처리용 정보기기에 대한 외부 불법 접근으로 인한 유출등 중 하나라도 해당하면 원칙적으로 인지 후 72시간 이내에 보호위원회 또는 전문기관에 한다. 예외·우선 신고 및 보완 절차는 시행령 제40조를 확인한다.
   - 유출등 사실 통지에는 법 제34조에 따라 유출등 항목, 시점·경위, 피해 최소화 방법, 대응 조치·피해 구제절차, 담당부서·연락처, 손해배상 청구·분쟁조정 등 피해자의 법적 권리와 행사 방법을 담는다.
   - 기준은 법 개정에 따라 바뀔 수 있으니 사고 시점의 개인정보보호위원회 안내를 확인한다.
5. **회고:** 원인, 탐지까지 걸린 시간, 재발 방지책을 기록하고 이 체크리스트에 반영한다. 고친 취약점과 같은 유형을 코드 전체에서 찾아 함께 고치고, 정적 분석 규칙이나 테스트를 추가해 같은 실수가 다시 들어오지 않게 한다. (근거: [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) RV.3.1~3.4 · [CISA Secure by Design](https://www.cisa.gov/securebydesign))

2026-12-16 확인 · [개인정보 보호법](https://www.law.go.kr/법령/개인정보보호법) · [개인정보위 가능성 통지 안내](https://www.korea.kr/multi/visualNewsView.do?newsId=148972151) · [개정법 해설](https://lawl.co.kr/brand/newsView.html?idx=1111)

관련 근거 — [시행령](https://www.law.go.kr/법령/개인정보보호법시행령) 제39·40조 · [개인정보 포털 유출등 대응 안내서](https://www.privacy.go.kr/front/bbs/bbsView.do?bbsNo=BBSMSTR_000000000049&bbscttNo=20918) · 상담 118. 상담과 정식 신고 접수를 구분하고 접수 증빙을 보관한다.

---

## 19. 표준 버전과 웹·API 위험별 검증표

### 19.1 기준 표준 버전

이 가이드는 **1개월마다** 검토한다. 외부 표준은 개정되면 순위와 이름이 바뀐다. 아래 "다음 확인"이 지나면 새 판이 나왔는지 확인하고, 바뀌었으면 관련 절과 검증표를 고친 뒤 확인일을 갱신한다.

| 표준 | 기준 버전 | 발표 | 개정 주기 (참고) | 확인일 | 다음 확인 |
|---|---|---|---|---|---|
| OWASP Top 10 | 2025 | 2025-11 | 약 4년 (2017 → 2021 → 2025) | 2026-12-16 | 2027-01-16 |
| OWASP API Security Top 10 | 2023 | 2023-06 | 약 4년 (2019 → 2023) | 2026-12-16 | 2027-01-16 |
| OWASP Top 10 for LLM Applications | 2026 | 2026 | 거의 매년 (2023 → 2025 → 2026) | 2026-12-16 | 2027-01-16 |
| OWASP Top 10 for Agentic Applications | 2026 | 2025-12 | 첫 판, 주기 미정 | 2026-12-16 | 2027-01-16 |
| OWASP ASVS | 5.0.0 | 2025-05 | 비정기 | 2026-12-16 | 2027-01-16 |
| NIST SP 800-63B | Rev. 4 | 2025 | 비정기 | 2026-12-16 | 2027-01-16 |
| NIST SSDF | 1.1 | 2022-02 | 비정기 (1.2 초안 2025-12-17 공개, 의견 수렴 2026-01-30 마감 — 확정 여부 확인) | 2026-12-16 | 2027-01-16 |
| 개인정보 보호법·시행령·안전성 확보조치 기준 | 확인일 현행 | — | 수시 개정 | 2026-12-16 | 2027-01-16 |

### 19.2 [OWASP Top 10:2025](https://owasp.org/Top10/2025/) (웹)

§16.7과 같이 한 행은 하나의 대표 검증이며 전체 표준의 준수 인증을 의미하지 않는다. 적용 여부와 증빙은 §17에 기록한다.

| ID | 위험 | 관련 절 | 합격 기준 |
|---|---|---|---|
| A01 | 접근 제어 실패 (SSRF 포함) | §6·§3 | 다른 계정의 토큰으로 상세·목록·내보내기를 요청하면 거부되고, 사용자가 준 URL로 내부·메타데이터 주소를 요청할 수 없다. |
| A02 | 보안 설정 오류 | §10·§15 | 운영 응답에 보안 헤더가 있고 디버그 모드·개발용 우회·기본 계정이 없다. |
| A03 | 소프트웨어 공급망 실패 | §14 | lock 파일 기준으로 설치하고, 취약점 검사의 높음·치명 항목은 0건이거나 사유가 기록돼 있다. |
| A04 | 암호화 실패 | §9·§4 | 비밀번호는 전용 해시로 저장되고, 전 구간이 HTTPS이며, 보안 용도의 난수는 암호학적 난수 생성기에서 나온다. |
| A05 | 인젝션 | §3 | 쿼리·명령에 문자열 조합이 없고, 스크립트 삽입 시도가 화면에 텍스트로만 보인다. |
| A06 | 안전하지 않은 설계 | §2·§16.2 | 기능 설계 기록에 §2 질문의 답이 있고, 선점·쿠폰·발송 같은 업무 흐름에 한도가 있다. |
| A07 | 인증 실패 | §4·§5 | 반복된 로그인 실패가 제한되고, 로그아웃·비밀번호 변경 뒤에는 기존 세션이 거부된다. |
| A08 | 소프트웨어·데이터 무결성 실패 | §14·§11·§10 | 서명이 틀린 웹훅은 거부되고, 외부 CDN 스크립트의 SRI 적용 여부는 §10의 [권장] 기준으로 기록하며, 신뢰할 수 없는 데이터를 객체로 역직렬화하지 않는다. |
| A09 | 보안 로깅·알림 실패 | §13 | 로그인 실패·권한 거부·관리자 작업이 기록되고, 급증하면 알림이 오며, 로그에 비밀값이 없다. |
| A10 | 예외 상황 처리 미흡 | §13·§1 | 권한 확인이나 외부 호출 중에 오류를 일으켜도 거부로 끝나고, 응답에 내부 정보가 나오지 않는다. |

### 19.3 [OWASP API Security Top 10 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)

| ID | 위험 | 관련 절 | 합격 기준 |
|---|---|---|---|
| API1 | 객체 수준 권한 부재 (BOLA) | §6 | 다른 사용자의 객체 ID로 바꾼 요청은 거부된다. |
| API2 | 인증 실패 | §4·§5 | 만료되거나 서명이 틀린 토큰은 거부되고, 인증 경로에는 시도 제한이 있다. |
| API3 | 객체 속성 수준 권한 부재 (BOPLA) | §3·§11 | 요청에 넣은 권한·관리자 속성은 무시되고, 응답에 해시·내부 필드가 없다. |
| API4 | 무제한 자원 소비 | §11·§3·§12 | 페이지 크기·본문 크기·업로드 크기에 상한이 있고, 발송·업로드에 레이트 리밋이 있다. |
| API5 | 기능 수준 권한 부재 (BFLA) | §6 | 일반 사용자 토큰으로 관리자 API를 호출하면 거부된다. |
| API6 | 민감한 업무 흐름 무제한 접근 | §16.2·§11 | 가입·쿠폰·예약을 자동으로 반복하면 한도에 걸린다. |
| API7 | 서버 측 요청 위조 (SSRF) | §3 | 내부·메타데이터 주소 요청이 차단되고, 허용되지 않은 곳으로의 리다이렉트를 따라가지 않는다. |
| API8 | 보안 설정 오류 | §10·§15 | CORS 허용 목록이 정확하고, 불필요한 메서드와 오류 상세가 노출되지 않는다. |
| API9 | 부적절한 인벤토리 관리 | §11 | 공개 API 목록이 있고, 옛 버전 엔드포인트가 보호 없이 남아 있지 않다. |
| API10 | 안전하지 않은 API 소비 | §11·§13 | 외부 API 응답도 검증하고, 외부 호출에는 타임아웃이 있으며, 웹훅은 발신 증명을 확인한다. |

---

## 20. 참고 자료

| 자료 | 내용 |
|---|---|
| OWASP Top 10 (2025) — owasp.org/Top10 | 웹 애플리케이션 10대 위험 |
| OWASP ASVS 5.0.0 — owasp.org/www-project-application-security-verification-standard | 항목별 보안 검증 기준 (레벨 1~3) |
| OWASP Cheat Sheet Series — cheatsheetseries.owasp.org | 주제별 구현 가이드 (인증, 세션, CSP, 업로드 등) |
| OWASP API Security Top 10 (2023) — owasp.org/API-Security | API 10대 위험 |
| [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) | LLM01~10 · 모델을 사용하는 애플리케이션 |
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf) | ASI01~10 · 도구 실행과 작업 위임 |
| MDN Web Security — developer.mozilla.org/docs/Web/Security | 브라우저 보안 기능 설명 |
| KISA 보호나라 — boho.or.kr | 국내 보안 가이드, 취약점 정보 |
| 개인정보보호위원회 — pipc.go.kr | 개인정보 보호법, 안전성 확보조치 기준 고시 |
| NIST SP 800-63B-4 | [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html) 인증 정책 |

자동화·AI 자료 — [봇](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet) · [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) · [API](https://owasp.org/API-Security/editions/2023/en/0x11-t10/) · [LLM](https://genai.owasp.org/top-10-for-llm-applications-2026/) · [에이전트](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)

국내 법령 — [법](https://www.law.go.kr/법령/개인정보보호법) · [시행령](https://www.law.go.kr/법령/개인정보보호법시행령) · [고시](https://www.law.go.kr/행정규칙/개인정보의안전성확보조치기준)

---

*이 문서는 일반적인 체크리스트입니다. 법적 의무(특히 개인정보 보호법)는 서비스 규모와 업종에 따라 달라지므로 실제 적용 시 최신 법령을 확인하세요.*
