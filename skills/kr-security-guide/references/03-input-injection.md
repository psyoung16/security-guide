> 원본: `security-handbook-v1.13.md` §3 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
