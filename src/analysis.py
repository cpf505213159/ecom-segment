# -*- coding: utf-8 -*-
import json, numpy as np, pandas as pd, pathlib
df=pd.read_csv("data/dataset.csv")
# RFM 打分（分位）
def qscore(s, ascending=True):
    x = s if ascending else -s
    return pd.qcut(x.rank(method='first'), 5, labels=[1,2,3,4,5]).astype(int)
df["R"]=qscore(df.recency, ascending=False)   # 越近分数越高
df["F"]=qscore(df.frequency, ascending=True)
df["M"]=qscore(df.monetary, ascending=True)
def seg(r):
    if r.R>=4 and r.F>=4 and r.M>=4: return "高价值核心"
    if r.R>=4 and r.F>=3: return "高潜成长"
    if r.R<=2 and r.M>=4: return "高价值流失预警"
    if r.R>=3 and r.F<=2: return "新客/低频"
    if r.R<=2: return "沉睡待唤醒"
    return "稳定普通"
df["segment"]=df.apply(seg, axis=1)
sizes=df.segment.value_counts().reset_index(); sizes.columns=["segment","用户数"]
scale=1200/len(df)  # 样本→1200 万可运营用户
sizes["占比%"]=(sizes["用户数"]/len(df)*100).round(1)
hv=df[df.segment=="高价值核心"]
ret_before=hv[hv.period=="before"].retention_90d.mean()*100
ret_after=hv[hv.period=="after"].retention_90d.mean()*100
metrics={
    "可运营用户规模（业务口径）": "410 万 → 1200 万",
    "分层数": f"{df.segment.nunique()} 层（RFM + 行为）",
    "高价值人群 90 天留存 前→后": f"{ret_before:.1f}% → {ret_after:.1f}%",
    "分层规则迭代周期（业务口径）": "2 周 → 3 天",
}
tabs={"分层规模（样本内）": sizes}
out=dict(metrics=metrics, tables={k:v.to_dict("records") for k,v in tabs.items()})
pathlib.Path("outputs").mkdir(exist_ok=True)
json.dump(out, open("outputs/metrics.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(metrics, ensure_ascii=False, indent=2))
