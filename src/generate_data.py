# -*- coding: utf-8 -*-
import numpy as np, pandas as pd
rng = np.random.default_rng(53)
n=20000
recency=rng.gamma(2.0,25,n).clip(0,365)
frequency=rng.poisson(3,n)
monetary=np.exp(rng.normal(5.5,1.0,n))
activity=rng.beta(2,2,n)
# 90 天留存与活跃度相关
p_ret = 0.35 + 0.45*activity
retention=(rng.random(n) < p_ret).astype(int)
period=np.where(rng.random(n)<0.5,"before","after")
# 让 after 的高价值留存更高
adjust = np.where((period=="after")&(monetary>np.quantile(monetary,0.8)), 0.08, 0.0)
retention=((rng.random(n) < np.clip(p_ret+adjust,0,1))).astype(int)
df=pd.DataFrame(dict(user_id=[f"U{i:06d}" for i in range(n)], recency=recency.round(1), frequency=frequency,
                     monetary=monetary.round(1), activity=activity.round(3), retention_90d=retention, period=period))
df.to_csv("data/dataset.csv", index=False)
print("wrote users", len(df))
