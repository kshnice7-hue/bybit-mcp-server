import unittest

from server import call, handle


class CalcTests(unittest.TestCase):
    def test_long_liquidation(self):
        out = call("liquidation_price", {"side": "long", "entry_price": 45000, "leverage": 5})
        self.assertEqual(out["liquidation_price"], 36225.0)
        self.assertEqual(out["distance_pct"], 19.5)

    def test_short_liquidation(self):
        out = call("liquidation_price", {"side": "short", "entry_price": 45000, "leverage": 5})
        self.assertEqual(out["liquidation_price"], 53775.0)

    def test_fee_defaults(self):
        self.assertEqual(call("trading_fee", {"notional_usdt": 10000})["fee_usdt"], 5.5)
        self.assertEqual(call("trading_fee", {"notional_usdt": 10000, "maker": True})["fee_usdt"], 2.0)

    def test_funding(self):
        out = call("funding_cost", {"notional_usdt": 10000, "funding_rate_pct": 0.01, "periods": 3})
        self.assertEqual(out["per_8h_usdt"], 1.0)
        self.assertEqual(out["total_usdt"], 3.0)

    def test_mcp_handshake_and_tools(self):
        init = handle({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init["result"]["serverInfo"]["name"], "bybit-calc")
        tools = handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertEqual(len(tools["result"]["tools"]), 3)


if __name__ == "__main__":
    unittest.main()
