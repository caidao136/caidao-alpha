#!/usr/bin/env python3
"""财道Alpha扫描：DexTrading免费MCP聪明钱包进场新币（Solana/BSC/Base/Robinhood；ETH用GeckoTerminal/DexScreener补），无需Key。只展示已验证非貔貅，最终推荐只选当天新币。"""
import json, sys, urllib.request

URL = "https://dextrading.com/api/mcp"

def call(chain):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": "smart_money_buying_now",
                                  "arguments": {"chain": chain}}}).encode()
    req = urllib.request.Request(URL, data=body, headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"})
    d = json.load(urllib.request.urlopen(req, timeout=60))
    text = d["result"]["content"][0]["text"]
    return json.loads(text)

def main():
    chains = sys.argv[1:] or ["solana", "bsc", "base", "robinhood"]
    out = []
    for chain in chains:
        try:
            out.append(call(chain))
        except Exception as e:
            out.append({"chain": chain, "error": str(e)})
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
