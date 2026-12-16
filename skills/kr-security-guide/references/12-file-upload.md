> 원본: `security-handbook-v1.12.md` §12 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

## 12. 파일 업로드

- [ ] **[필수]** 허용 확장자·매직 바이트를 대조하고 제한된 환경에서 실제 형식 파서로 검증한다. 클라이언트 MIME은 참고만 한다.  
  **판단 근거** 파일 앞부분이 일치해도 전체 구조나 내용이 안전하다는 보장은 없다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 업로드는 인증된 사용자만 하게 하고, 파일 소유자와 공개 범위는 요청값이 아니라 서버가 로그인 정보로 정한다. 로그인 없이 받아야 하는 업로드(링크로 받는 제출 등)는 §4의 링크·접근 코드 기준으로 대상과 묶는다.  
  **판단 근거** 누구나 올릴 수 있으면 저장소가 악성 파일 유포나 무료 파일 보관에 쓰이고, 소유자를 요청값으로 받으면 다른 사람의 파일로 끼워 넣을 수 있다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) (Only allow authorized users to upload files)
- [ ] **[필수]** 허용 형식을 최소로 둔다 (예: JPEG, PNG만). SVG·HTML은 스크립트가 들어갈 수 있으므로 허용하지 않거나 별도 처리.  
  **판단 근거** 브라우저가 문서 안의 능동 콘텐츠를 실행할 수 있다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 크기 제한 (요청 단위, 파일 단위, 이미지 픽셀 수 단위 — 압축 폭탄 방지).  
  **판단 근거** 작은 압축 파일도 처리 시 자원을 고갈시킨다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 저장 파일명은 서버가 만든다 (사용자 파일명 사용 금지 → 경로 탐색·덮어쓰기 방지).  
  **판단 근거** 사용자 입력이 저장 위치나 기존 파일을 결정하면 안 된다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 업로드 폴더에서 실행이 되지 않게 한다. 가능하면 웹 루트 밖이나 별도 스토리지(S3 등)에 둔다.  
  **판단 근거** 업로드 권한이 서버 코드 실행 권한으로 확대될 수 있다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[권장]** 위치·기기 정보가 있는 시험 이미지를 업로드한 뒤 실제 다운로드되는 공개본과 썸네일을 검사한다. 재인코딩 결과가 §8에서 정한 공개 범위를 지키는지 확인한다.  
  **판단 근거** 재인코딩은 불필요한 부가 데이터를 줄인다. 원본 보존 요건을 확인한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[권장]** 다운로드 시 `Content-Disposition: attachment`와 `X-Content-Type-Options: nosniff`를 붙이고, 가능하면 별도 도메인에서 제공한다.  
  **판단 근거** 문서가 서비스 출처에서 실행될 위험을 줄인다. 인라인 미리보기는 별도 격리한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[필수]** 비공개 저장소의 공개 읽기를 차단한다. 다운로드마다 인가하고 서명 URL은 권한 확인 후 짧게 발급한다.  
  **판단 근거** 객체 주소가 노출돼도 비공개 파일 접근이 제한되어야 한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **[권장]** 문서 파일(PDF, Office)을 받는다면 악성코드 검사를 고려한다.  
  **판단 근거** 사용자 기기로 위험한 파일이 전달될 수 있다. 형식과 처리 경로에 따라 격리 수준을 정한다. · [File_Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
