> 원본: `security-handbook-v1.10.md` §6 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

## 6. 권한 (접근 제어)

> 권한 판단에는 주체, 조직, 대상, 행위, 현재 상태를 포함한다.

- [ ] **[필수]** **모든 요청마다 서버에서** "이 사용자가 이 리소스에 이 작업을 할 수 있는가"를 확인한다.  
  **판단 근거** 인증된 사용자도 모든 자원에 접근할 권한은 없다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[필수]** 권한은 기본으로 거부한다. 프레임워크 설정에서 모든 경로에 로그인을 요구하고, 로그인·외부 콜백·공개 페이지처럼 열어야 하는 경로만 목록으로 연다. 전체를 열어 두고(`permitAll()` 등) 서비스 코드마다 권한을 확인하는 구조로 두지 않는다.  
  **판단 근거** 전부 열어 두고 필요한 곳만 막는 방식은 개발이 빠르지만, 확인 코드를 하나만 빠뜨려도 그 API는 아무 경고 없이 공개된다. 예전에는 아무도 모르는 경로로 남기도 했지만, 지금은 봇과 AI 크롤러가 공개된 경로를 자동으로 훑기 때문에 빠진 곳이 금방 드러난다(§16.1·§16.2). 기본값이 거부면 확인을 잊어도 "열림"이 아니라 "안 됨"으로 드러난다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) (Deny by Default)
- [ ] **[필수]** ID만 바꿔서 남의 데이터를 보는 공격(IDOR)을 막는다:  
  **판단 근거** 식별자는 소유권을 증명하지 않는다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
  ```js
  // 나쁨: 누구든 id만 알면 조회
  db.get('SELECT * FROM orders WHERE id = ?', id)
  // 좋음: 소유자 조건을 항상 함께
  db.get('SELECT * FROM orders WHERE id = ? AND user_id = ?', id, req.user.id)
  ```
- [ ] **[필수]** 관리자 API는 경로를 숨기는 것으로 보호하지 않는다. 미들웨어로 권한을 확인한다.  
  **판단 근거** 관리 주소가 알려져도 일반 사용자의 접근을 차단해야 한다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[필수]** 역할·권한을 부여하는 기능도 권한 확인 대상이다. 위임 관리자(하위·고객사 관리자)가 자기보다 높은 역할을 주거나, 맡은 범위 밖 사용자·조직을 바꾸거나, 마지막 최고 관리자를 없애지 못하게 한다. 역할이 바뀌면 기존 세션·토큰에 바로 반영한다.  
  **판단 근거** 권한 부여 기능이 위임 관리자에게 열리면 스스로 최고 권한을 얻는 경로가 되고, 토큰에 남은 이전 권한은 만료까지 유효하다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (8.2.1·8.3.2)
- [ ] **[필수]** 목록·검색·내보내기·통계 API도 권한 확인 대상이다 (단건 조회만 막고 목록에서 새는 경우가 많음).  
  **판단 근거** 단건 권한 검사만으로는 대량 조회 경로가 보호되지 않는다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[권장]** 권한 확인은 한곳(미들웨어·정책 함수)에 모으고, 라우트마다 직접 쓰지 않는다.  
  **판단 근거** 정책 누락을 줄이되 업무별 판단은 도메인 계층에 둘 수 있다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[권장]** 추측하기 어려운 ID(UUID, 랜덤 ID)를 쓴다. 단, 이것은 보조 수단이며 권한 확인을 대신하지 않는다.  
  **판단 근거** 순차 탐색을 어렵게 하지만 유출된 ID에는 효과가 없다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **[필수]** 상태 변경(결제, 승인, 삭제)은 현재 상태를 확인하고 원자적으로 처리한다 (경쟁 조건 방지: `UPDATE ... WHERE status = 'pending'` 후 변경된 행 수 확인). 완료·취소처럼 끝난 상태에서는 이후 변경을 거부하고, 정해진 단계를 건너뛰지 못하게 한다.  
  **판단 근거** 동시 승인·차감이 중복되면 사후 복구가 어렵다. 끝난 건이 다시 바뀌면 이미 확정된 결과가 뒤집힌다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (2.3.1)
- [ ] **[필수]** 상태를 확인한 뒤 외부 시스템을 호출하는 작업(승인 요청, 결제 요청, 발송)은 호출 **전에** 행 잠금이나 상태 선점(`UPDATE ... SET status = 'sending' WHERE status = 'draft'`)으로 한 요청만 진행시키고, 외부에서 받은 문서·거래 ID에는 유일 제약을 둔다. 화면의 버튼 잠금만으로 막지 않는다.  
  **판단 근거** 확인과 외부 호출 사이에 같은 요청이 겹치면 외부 시스템에 두 건이 남고, 되돌릴 수 있는지는 외부 시스템에 달린다. · [Transaction_Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html) · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (15.4.2·2.3.3)
- [ ] **[필수]** 다른 사용자·조직과 권한 회수 계정으로 거부를 검증한다. 정책상 403 또는 404와 함께 데이터·이벤트 무변경도 확인한다.  
  **판단 근거** 오류 응답 뒤에도 저장이나 발송이 일어날 수 있다. · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
