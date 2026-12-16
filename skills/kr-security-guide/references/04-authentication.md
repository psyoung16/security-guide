> 원본: `security-handbook-v1.11.md` §4 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
