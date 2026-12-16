> 원본: `security-handbook-v1.12.md` §10 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
