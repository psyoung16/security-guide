> 원본: `security-handbook-v1.13.md` §15 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
