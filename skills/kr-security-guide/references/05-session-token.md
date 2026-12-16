> 원본: `security-handbook-v1.11.md` §5 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
