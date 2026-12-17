> 원본: `security-handbook-v1.13.md` §6 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
