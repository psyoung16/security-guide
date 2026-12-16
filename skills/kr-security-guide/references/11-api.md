> 원본: `security-handbook-v1.12.md` §11 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
