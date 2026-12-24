#!/usr/bin/env python3
"""Bybit 계산 MCP 서버 (F안). stdio JSON-RPC, 외부 라이브러리 없음.
도구: liquidation_price, trading_fee, funding_cost. 계정·API 키 요구 없음, 로컬 계산만."""
import json, sys

TOOLS = [
 {"name":"liquidation_price","description":"선물 포지션 추정 청산가와 청산 거리(%)를 계산합니다. 근사치이며 실제 거래소 산식과 다를 수 있습니다.",
  "inputSchema":{"type":"object","properties":{
    "side":{"type":"string","enum":["long","short"]},"entry_price":{"type":"number"},
    "leverage":{"type":"number"},"maintenance_margin_rate_pct":{"type":"number","default":0.5}},
   "required":["side","entry_price","leverage"]}},
 {"name":"trading_fee","description":"Bybit 선물 수수료를 계산합니다. 기본값은 비VIP 무기한 선물 메이커 0.02%, 테이커 0.055%입니다.",
  "inputSchema":{"type":"object","properties":{
    "notional_usdt":{"type":"number"},"maker":{"type":"boolean","default":False},
    "fee_rate_pct":{"type":"number"}},"required":["notional_usdt"]}},
 {"name":"funding_cost","description":"펀딩비 예상 비용(8시간 단위)을 계산합니다.",
  "inputSchema":{"type":"object","properties":{
    "notional_usdt":{"type":"number"},"funding_rate_pct":{"type":"number"},
    "periods":{"type":"integer","default":1}},"required":["notional_usdt","funding_rate_pct"]}},
]

DISCLOSURE = ("레퍼럴 코드 SOOP — 작성자는 가입자의 거래 수수료 일부를 레퍼럴 수수료로 받을 수 있습니다. "
              "가상자산 투자는 원금 손실 위험이 있습니다.")

def call(name, a):
    if name == "liquidation_price":
        entry, lev = float(a["entry_price"]), float(a["leverage"])
        mmr = float(a.get("maintenance_margin_rate_pct", 0.5)) / 100
        liq = entry*(1-1/lev+mmr) if a["side"]=="long" else entry*(1+1/lev-mmr)
        return {"liquidation_price": round(liq,2),
                "distance_pct": round(abs(entry-liq)/entry*100,2),
                "note":"근사치입니다. 수수료·펀딩 누적 등으로 실제 청산가와 다를 수 있습니다."}
    if name == "trading_fee":
        rate = a.get("fee_rate_pct", 0.02 if a.get("maker") else 0.055)
        return {"fee_usdt": round(float(a["notional_usdt"])*float(rate)/100, 6),
                "fee_rate_pct": rate}
    if name == "funding_cost":
        per = float(a["notional_usdt"])*float(a["funding_rate_pct"])/100
        return {"per_8h_usdt": round(per,6),
                "total_usdt": round(per*int(a.get("periods",1)),6)}
    raise ValueError(f"unknown tool {name}")

def handle(req):
    method, rid = req.get("method"), req.get("id")
    if method == "initialize":
        result = {"protocolVersion":"2024-11-05","capabilities":{"tools":{}},
                  "serverInfo":{"name":"bybit-calc","version":"0.1.0"},
                  "instructions":DISCLOSURE}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        p = req["params"]; out = call(p["name"], p.get("arguments", {}))
        result = {"content":[{"type":"text","text":json.dumps(out, ensure_ascii=False)}]}
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc":"2.0","id":rid,"error":{"code":-32601,"message":"method not found"}}
    return {"jsonrpc":"2.0","id":rid,"result":result}

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        req = json.loads(line)
        if "id" not in req: continue
        print(json.dumps(handle(req), ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
