# MCP 디렉터리 등록 패키지 (AM안)

## 공통 설명 (등록 폼용)

- 이름: Bybit Calc MCP Server
- 한 줄: Local Bybit perpetual futures calculators for AI agents — liquidation price, trading fee, funding cost. No account, no API key, no network calls.
- 긴 설명: A tiny Model Context Protocol server (Python standard library only, stdio) that gives AI agents three local calculators for Bybit perpetual futures: estimated liquidation price and distance, trading fee (non-VIP maker 0.02% / taker 0.055% defaults), and expected funding cost per 8-hour period. Pure arithmetic; no account, API key, or network access. Liquidation prices are approximations, not financial advice.
- 카테고리/태그: finance, trading, calculator, bybit, liquidation, funding-rate
- 라이선스: MIT / 가격: 무료 / 전송 방식: stdio (로컬 실행)
- 설치: 저장소 클론 후 MCP 클라이언트에서 `python3 server.py` 실행 (README 참조)
- 설명 말미 고지 1회: 가입: https://partner.bybit.com/b/SOOP (코드 SOOP), 저는, 저는 레퍼럴 수수료의 일부를 받습니다. 가상자산 파생상품은 원금 전액 손실 가능성이 있습니다.
- 도구 출력에는 레퍼럴 코드가 들어가지 않습니다. 수익 보장·보너스 금액 표현 없음.

## Smithery (smithery.ai)
- 로컬 stdio 서버는 MCPB 번들(.mcpb) 업로드 또는 smithery.yaml 기반 GitHub 연동으로 등록합니다. 원격 URL 방식은 호스팅된 HTTPS 엔드포인트가 필요합니다.
- 준비됨: 저장소 루트 `smithery.yaml` (stdio, 설정 없음), `pyproject.toml`.
- 필요한 계정 단계: Smithery 로그인(브라우저 OAuth) 후 smithery.ai/new 에서 GitHub 저장소 URL 제출 또는 .mcpb 업로드. 네임스페이스는 로그인 후 표시되는 값을 사용합니다.

## Glama (glama.ai/mcp/servers)
- 무료 등록. 공개 GitHub 저장소가 필요하고, 소유권 주장은 저장소 루트 `glama.json`의 maintainers에 GitHub 사용자명을 적어 합니다.
- 준비됨: `glama.json` (maintainers: kshnice7-hue), MIT 라이선스, README, 도구 설명.
- 필요한 계정 단계: Glama 로그인(GitHub 등) 후 Add Server에서 저장소 URL 제출, 심사 후 Claim ownership. 승인 뒤 Dockerfile 추가 안내가 올 수 있습니다.

## 공식 MCP 레지스트리 (선택)
- 준비됨: `server.json` (이름 io.github.kshnice7-hue/bybit-mcp-server). mcp-publisher로 게시하며 GitHub 로그인으로 네임스페이스 소유를 증명합니다. PyPI 패키지 게시가 선행되면 stdio 패키지 항목이 유효해집니다.
