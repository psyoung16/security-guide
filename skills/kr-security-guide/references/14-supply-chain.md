> 원본: `security-handbook-v1.10.md` §14 · 자동 생성 (`scripts/split.py`) — 직접 고치지 말 것

## 14. 의존성과 공급망

- [ ] **[필수]** 앱 빌드는 잠금 파일이나 동등한 버전·무결성 고정 방식을 사용하고 CI에서 일치 여부를 확인한다.  
  **판단 근거** 같은 소스에서 검토하지 않은 의존성이 설치될 수 있다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** 정기적으로 취약점 검사: `npm audit`, `pip-audit`, GitHub Dependabot, Snyk, OSV-Scanner.  
  **판단 근거** 배포 뒤 새로 공개되는 취약점도 추적해야 한다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** 취약점 조치 기한을 등급별로 미리 정해 문서로 둔다. CISA KEV에 오른 취약점은 KEV 데이터의 조치 기한을 참고한다. 기한을 넘긴 구성 요소를 배포하려면 대체 통제·승인자·만료일을 남긴다.  
  **판단 근거** 기한이 없으면 검사 결과가 쌓이기만 하고, 실제 악용 중인 취약점도 다른 작업 뒤로 밀린다. · [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) RV.2.2 · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (15.1.1·15.2.1)
- [ ] **[권장]** 패키지 관리자를 거치지 않고 직접 넣은 라이브러리(`libs/*.jar`, 복사한 JS·DLL, 공급사 SDK)는 의존성 검사에 잡히지 않는다. 이름·버전·출처·담당자를 구성 목록(SBOM)에 따로 적고, 공급사 보안 공지를 확인할 사람을 정한다.  
  **판단 근거** 잠금 파일 기반 검사가 0건이어도 이 파일들은 검사 대상에 없었을 수 있다. · [ASVS](https://owasp.org/www-project-application-security-verification-standard/) (15.1.2) · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** 새 패키지를 넣기 전 확인: 이름 오타(타이포스쿼팅), 다운로드 수, 유지보수 상태, 최근 소유자 변경, 설치 스크립트(`postinstall`).  
  **판단 근거** 패키지는 빌드 중에도 코드를 실행할 수 있다. 다운로드 수는 신뢰의 증명이 아니다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** 의존성 수를 줄인다. 10줄짜리 기능 때문에 패키지를 추가하지 않는다.  
  **판단 근거** 검토 범위를 줄인다. 보안 기능을 직접 구현하는 근거로 쓰지 않는다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** 설치 스크립트를 기본으로 막는다 (`npm config set ignore-scripts true`, 필요한 것만 허용).  
  **판단 근거** 빌드 시 임의 실행을 줄인다. 네이티브 모듈은 예외가 필요할 수 있다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** 일반 업데이트는 단계적으로 적용하고 긴급 패치는 영향 평가와 테스트 후 신속히 반영한다.  
  **판단 근거** 초기 결함 노출을 줄이지만 보안 패치 지연도 위험하다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[필수]** GitHub Actions는 버전 태그 대신 커밋 SHA로 고정하고, 워크플로 권한(`permissions:`)을 최소로 둔다.  
  **판단 근거** 변경 가능한 태그와 쓰기 권한이 결합되면 배포물까지 바뀔 수 있다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
- [ ] **[권장]** CI에서 클라우드로 배포할 때는 장기 액세스 키를 저장소 비밀값으로 두지 않고, OIDC로 작업마다 단기 자격증명을 받는다.  
  **판단 근거** 장기 키는 유출되면 폐기할 때까지 계속 쓰이고, OIDC 자격증명은 한 작업 동안만 유효하다. · [GitHub OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)
- [ ] **[권장]** Docker 베이스 이미지는 공식·최소 이미지(distroless, alpine, slim)를 쓰고 정기적으로 갱신한다.  
  **판단 근거** 불필요한 구성 요소를 줄인다. 런타임 호환성과 패치 지원을 함께 본다. · [Software_Supply_Chain_Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html)
