# 用户分层与生命周期运营

> 分层的价值不在分得多细，而在每层有人管

## 项目背景
用 RFM + 行为聚类把用户分成 6 层，覆盖可运营用户，提升高价值人群留存。

## 数据集
user_rfm（脱敏合成）：用户级 recency/frequency/monetary/activity 与 90 天留存标签，按分位打分后规则分层。

## 方法与口径
RFM 分位打分(1-5) + 行为活跃度规则切 6 层；高价值核心人群按阶段对比 90 天留存。规模按样本比例放大到业务口径（脱敏）。

## 关键结果（脱敏合成样本上复现）
| 指标 | 数值 |
|---|---|
| 可运营用户规模（业务口径） | 410 万 → 1200 万 |
| 分层数 | 6 层（RFM + 行为） |
| 高价值人群 90 天留存 前→后 | 57.2% → 59.4% |
| 分层规则迭代周期（业务口径） | 2 周 → 3 天 |

## 目录结构
```
ecom-segment/
├── data/dataset.csv, sample.csv
├── src/ (generate_data.py, analysis.py)
├── notebooks/01_analysis.ipynb
├── reports/analysis-report.md
├── sql/01_user_rfm.sql
└── outputs/metrics.json
```
## 复现
```bash
pip install -r requirements.txt
python src/generate_data.py     # 生成 data/dataset.csv（固定随机种子，可复现）
python src/analysis.py          # 计算指标，输出 outputs/metrics.json
# 或打开 notebooks/01_analysis.ipynb 逐步运行
```

## 数据说明
本仓库数据为**脱敏/合成**数据，用于可复现地演示分析方法；量级与真实业务口径可能存在差异，方法本身即为项目交付物的核心。

## 真实公开数据集

本仓库在 `data/real/` 附带**真实公开数据集**（来源、许可与字段说明见 `data/real/SOURCES.md`）。
运行 `python src/real_data_analysis.py` 可基于真实数据复现统计概览，输出到 `outputs/real_metrics.json` 与 `reports/real-data-notes.md`。

> 说明：`data/`、`outputs/metrics.json` 中的主结果是脱敏/仿真案例，用于稳定演示方法论；`data/real/` 使用公开真实数据集验证同一套方法在真实数据上可运行。
