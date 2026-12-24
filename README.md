# Bybit Calc MCP Server

A tiny [Model Context Protocol](https://modelcontextprotocol.io) server that gives AI agents three local calculators for Bybit perpetual futures. No account, no API key, no network calls — pure arithmetic over stdio, Python standard library only.

한국어: AI 에이전트가 호출하는 Bybit 선물 계산 도구 서버입니다. 계정·API 키를 요구하지 않고 로컬 계산만 합니다.

## Tools

| Tool | What it calculates |
|---|---|
| `liquidation_price` | Estimated liquidation price and distance (%) for a long/short position. Approximation only. |
| `trading_fee` | Perpetual futures fee. Defaults: non-VIP maker 0.02%, taker 0.055%. |
| `funding_cost` | Expected funding cost per 8-hour period and in total. |

Example: long at 45,000 with 5x leverage → estimated liquidation price 36,225 (19.5% away).

## Install

Requires Python 3.8+. Clone the repo, then point your MCP client at `server.py`:

```json
{
  "mcpServers": {
    "bybit-calc": {
      "command": "python3",
      "args": ["/path/to/bybit-mcp-server/server.py"]
    }
  }
}
```

Works with any stdio MCP client (Claude Desktop, Cursor, etc.). Run the tests with:

```
python3 -m unittest
```

## Disclaimer

Liquidation prices are approximations; actual exchange calculations include fees, funding accrual, and tiered maintenance margin, so real values will differ. This is a calculator, not financial advice. Cryptocurrency trading carries risk of loss of principal.

Sign up: https://partner.bybit.com/b/SOOP (referral code SOOP) — the author may receive part of a referred user's trading fees as referral commission. 가상자산 투자는 원금 손실 위험이 있습니다.

## License

MIT
