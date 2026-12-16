> 원본: `security-handbook-v1.12.md` §13 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
