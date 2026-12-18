from clean_trades import clean_trades

df = clean_trades()

out = df.groupby("commodity").agg(
    trades=("trade_id", "count"),
    volume=("volume_bbl", "sum"),
    notional=("notional", "sum"),
)
out["vwap"] = (out["notional"] / out["volume"]).round(2)
print(out.sort_values("volume", ascending=False))
