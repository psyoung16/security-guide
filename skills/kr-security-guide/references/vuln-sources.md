# 취약점 동향 확인: 출처와 절차

> 직접 작성한 참고 파일 (`scripts/split.py`가 건드리지 않음).
> 확인일: 2026-12-16 · 다음 확인: 2027-01-16 (매월)

취약점은 매주 새로 나오므로 이 가이드에 목록으로 적지 않는다. 대신 **점검할 때마다 프로젝트가 실제로 쓰는 의존성을 기준으로 아래 출처를 조회**한다. 큰 사고에서 얻은 교훈은 `references/vuln-lessons.md`에 따로 기록한다.

## 1. 확인 순서

1. **프로젝트 의존성 검사** — 언어별 도구로 알려진 취약점을 뽑는다.
   - Node.js: `npm audit --json` (pnpm: `pnpm audit --json`, yarn: `yarn npm audit --json`)
   - Python: `pip-audit -f json`
   - 여러 언어·lock 파일: `osv-scanner scan --format json .`
2. **실제 악용 여부 표시** — 결과를 `scripts/vuln_check.py`에 넣어 CISA KEV(실제 악용이 확인된 취약점 목록)에 있는지 확인한다. KEV에 있으면 심각도 점수와 관계없이 **최우선**이다.
   ```
   npm audit --json > audit.json
   python3 {스킬 경로}/scripts/vuln_check.py audit.json
   ```
   검사 도구가 정상적인 JSON 보고서를 생성했는지 확인한다. pip-audit의 건너뛴 패키지는 별도로 점검한다. OSV 조회 실패나 CVE 미확인 항목은 재확인하고, KEV 미등재만으로 악용 여부를 단정하지 않는다.
3. **국내 공지 확인** — KISA 보호나라 보안공지에서 사용 중인 제품·프레임워크 이름으로 최근 공지를 찾는다. 국내에서 많이 쓰는 솔루션(그룹웨어, 결제 모듈, 국산 웹 서버 등)은 해외 DB에 늦게 올라오거나 없는 경우가 있다.
4. **프레임워크·AI 도구 공식 공지** — 쓰고 있는 주요 프레임워크와 AI 코딩 도구·MCP 서버의 보안 공지를 확인한다. 의존성 검사 도구는 설치된 패키지만 보므로, 개발 PC에 설치된 IDE·에이전트·MCP 서버의 취약점은 잡지 못한다.
5. **가이드 항목과 연결** — 찾은 취약점이 가이드의 어느 항목(§N)과 관련되는지, `references/vuln-lessons.md`의 지양 목록에 해당하는 습관이 있는지 함께 적는다.

## 2. 출처

| 출처 | 주소 | 무엇을 알 수 있나 | 형식 |
|---|---|---|---|
| **CISA KEV** (미국 사이버보안·인프라보안청) | https://www.cisa.gov/known-exploited-vulnerabilities-catalog · 데이터: https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json (미러: https://github.com/cisagov/kev-data) | **실제로 악용되고 있는** 취약점. 등재일, 조치 기한, 랜섬웨어 사용 여부 | JSON, CSV |
| **CISA Secure by Design** (경고문·Product Security Bad Practices) | https://www.cisa.gov/securebydesign · https://www.cisa.gov/securebydesign/alerts | 취약점 유형(SQL 인젝션, XSS, 경로 조작, 명령 실행, 기본 비밀번호)을 통째로 없애는 설계 원칙. **갱신 정체:** 경고문 마지막이 2025-02-12, Bad Practices 마지막 개정 2025-01-17 (2026-12-16 확인) — 원칙 근거로만 쓰고 최신 동향 출처로 보지 않는다 | 웹 |
| **OSV.dev** (Google 운영, 오픈소스 취약점 DB) | https://osv.dev · API: https://api.osv.dev/v1/vulns/{ID} | 패키지·버전별 취약점, GHSA·CVE·PYSEC 등 ID 사이 대응 | JSON API |
| **GitHub Advisory Database** | https://github.com/advisories | npm·PyPI·Maven 등 생태계별 공지 (GHSA ID). Dependabot의 기준 데이터 | 웹, API |
| **NVD** (미국 국가 취약점 DB) | https://nvd.nist.gov | CVE별 상세, CVSS 점수 | 웹, API |
| **KISA 보호나라 보안공지** | https://www.boho.or.kr/kr/bbs/list.do?menuNo=205020&bbsId=B0000133 | 국내 보안 업데이트 권고, 국내 솔루션 취약점 | 웹 게시판 |
| **KNVD** (국내 취약점 정보) | https://knvd.krcert.or.kr | 국내 취약점 DB | 웹 |
| 프레임워크 공식 공지 | 예: Next.js·React 보안 공지, Node.js Security Releases, Django·Spring 보안 공지 | 패치 버전과 임시 조치 | 웹, 메일링 |
| 공급망 공격 분석 | Socket, StepSecurity, Wiz, Aikido 등 보안 업체 블로그 | 악성 패키지·감염 버전 목록 (공식 DB보다 빠름) | 웹 |
| AI 도구·MCP 공지 | 사용 중인 AI IDE·에이전트·MCP 서버의 릴리스 노트와 보안 공지 | 에이전트·MCP 취약점 | 웹 |

## 3. 우선순위 판단

| 우선순위 | 조건 | 조치 |
|---|---|---|
| **최우선** | CISA KEV에 등재 (실제 악용 중), 또는 공급망 공격의 감염 버전이 설치됨 | 즉시 업데이트. 감염 버전이었다면 **설치한 시스템을 침해된 것으로 보고** 비밀값을 모두 교체 |
| 높음 | 심각도 치명·높음이고, 그 기능을 실제로 쓰며 외부에서 닿는 경로 | 다음 배포 전에 업데이트 |
| 보통 | 개발 도구 전용, 쓰지 않는 기능, 외부에서 닿지 않는 경로 | 정기 업데이트 때 처리, 사유 기록 |

판단할 때 "그 기능을 쓰는가"를 반드시 확인한다. 예: 엑셀 파일을 **만들기만** 하는 서비스에서 압축 해제 기능의 취약점은 악용 경로가 없다. 반대로 "우리는 그 기능을 안 쓴다"고 말하려면 근거(코드 위치)를 남긴다.

## 4. 주의

- 보안 업체 블로그와 언론 기사는 빠르지만 감염 버전·숫자가 서로 다를 때가 많다. 최종 판단은 공식 공지(GHSA, 프레임워크 공지, KEV)로 한다.
- CVE 번호가 없는 공급망 공격(악성 패키지)도 많다. OSV는 `MAL-` 접두사로 악성 패키지를 따로 관리한다.
