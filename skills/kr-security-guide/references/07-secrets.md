> 원본: `security-handbook-v1.10.md` §7 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

## 7. 비밀값 관리

- [ ] **[필수]** API 키·DB 비밀번호·서명 키를 코드에 쓰지 않는다. 환경변수나 비밀 관리 서비스(AWS Secrets Manager, Vault, Doppler, 1Password 등)를 쓴다.  
  **판단 근거** 코드 복사본과 빌드 기록에 비밀이 남는다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 비밀 환경 파일과 개인키는 버전 관리에서 제외한다. 예제에는 실제 값이 없어야 한다. 이미 추적 중인 파일은 `.gitignore`에 넣어도 제외되지 않으므로 `git rm --cached`로 추적을 끊고 `git ls-files`로 남아 있지 않은지 확인한다.  
  **판단 근거** 실수로 스테이징한 파일이 이력에 영구히 남을 수 있다. `.gitignore`에 적어 두고도 설정 파일이 계속 커밋되는 경우가 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [gitignore](https://git-scm.com/docs/gitignore)
- [ ] **[필수]** Docker 빌드 인자(`ARG`)나 `ENV`로 비밀값을 넣지 않는다. 빌드에 필요하면 빌드 비밀 마운트(`RUN --mount=type=secret`)를 쓰고, 실행에 필요하면 실행할 때 비밀 관리 서비스에서 주입한다.  
  **판단 근거** 빌드 인자와 환경변수는 최종 이미지에 남아, 이미지를 받을 수 있는 사람은 모두 볼 수 있다. · [Docker](https://docs.docker.com/build/building/secrets/)
- [ ] **[필수]** 실수로 커밋했다면 **히스토리에서 지우는 것으로 끝내지 말고 키를 즉시 폐기·재발급**한다.  
  **판단 근거** 이미 복제된 키는 이력 삭제로 회수되지 않는다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 프런트엔드 번들에 들어가는 값은 전부 공개된 것으로 간주한다 (`VITE_`, `NEXT_PUBLIC_` 접두사 변수 등).  
  **판단 근거** 배포된 파일은 누구나 내려받을 수 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[권장]** 커밋 전 비밀값 검사 도구: gitleaks, trufflehog, GitHub Secret Scanning.  
  **판단 근거** 사람의 누락을 줄인다. 동일한 검사를 CI에서 수행할 수도 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 개발·스테이징·운영 키를 분리하고, 권한 범위를 최소로 한다.  
  **판단 근거** 개발 환경 침해가 운영 데이터 유출로 이어진다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[권장]** 키를 주기적으로 교체할 수 있게 만든다 (여러 키를 동시에 받아 주는 구조).  
  **판단 근거** 교체 중 중단을 줄인다. 유출 키는 유예 없이 폐기한다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **[필수]** 로그·오류 메시지·분석 도구에 비밀값이 찍히지 않는지 확인한다.  
  **판단 근거** 모니터링 시스템의 조회자가 운영 권한을 얻을 수 있다. · [Secrets_Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
