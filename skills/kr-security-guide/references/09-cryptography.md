> 원본: `security-handbook-v1.10.md` §9 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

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
