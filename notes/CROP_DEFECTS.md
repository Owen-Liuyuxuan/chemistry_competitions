# CChO 理论卷面切片缺陷自动扫描报告

- **扫描范围**：CChO 理论题共 **195** 题（仅读取 `catalog/questions.json` 与 `derived/`，零模型调用）
- **疑似纯白/水印空条**（暗像素比例 `< 0.15%`）：**42** 张
- **疑似顶部截断残行**（顶部 3px 暗像素 `> 1.5%`）：**66** 张
- **疑似底部截断残行**（底部 3px 暗像素 `> 1.5%`）：**70** 张
- **极窄切片**（PDF 裁剪高度 `< 45 pt`）：**39** 张
- **高碎片化题目**（单题单侧切片 `>= 8` 张）：**8** 项

## 1. 疑似纯白 / 水印空条（优先清理）

| 题号 | 类别 | 页码 | 暗像素占比 | 图像尺寸 | 路径 |
|---|---|---:|---:|---|---|
| `ccho-2020-preliminary-1-q1` | solution | 2 | 0.000% | 1401×152 | `derived/ccho-2020-official-1-solutions/q01-solution-02.webp` |
| `ccho-2020-preliminary-1-q3` | solution | 3 | 0.000% | 1401×164 | `derived/ccho-2020-official-1-solutions/q03-solution-02.webp` |
| `ccho-2021-preliminary-1-q2` | solution | 2 | 0.000% | 1401×164 | `derived/ccho-2021-official-1-solutions/q02-solution-02.webp` |
| `ccho-2021-preliminary-1-q3` | solution | 3 | 0.000% | 1401×165 | `derived/ccho-2021-official-1-solutions/q03-solution-02.webp` |
| `ccho-2022-preliminary-1-q3` | solution | 3 | 0.000% | 1401×163 | `derived/ccho-2022-official-1-solutions/q03-solution-02.webp` |
| `ccho-2022-preliminary-1-q4` | solution | 4 | 0.000% | 1401×161 | `derived/ccho-2022-official-1-solutions/q04-solution-02.webp` |
| `ccho-2022-preliminary-1-q5` | solution | 5 | 0.000% | 1401×162 | `derived/ccho-2022-official-1-solutions/q05-solution-02.webp` |
| `ccho-2022-preliminary-1-q6` | solution | 6 | 0.000% | 1401×161 | `derived/ccho-2022-official-1-solutions/q06-solution-02.webp` |
| `ccho-2022-preliminary-1-q7` | solution | 7 | 0.000% | 1401×218 | `derived/ccho-2022-official-1-solutions/q07-solution-02.webp` |
| `ccho-2022-preliminary-1-q9` | solution | 11 | 0.000% | 1401×162 | `derived/ccho-2022-official-1-solutions/q09-solution-04.webp` |
| `ccho-2022-preliminary-2-q2` | solution | 2 | 0.000% | 1401×164 | `derived/ccho-2022-official-2-solutions/q02-solution-02.webp` |
| `ccho-2022-preliminary-2-q5` | solution | 4 | 0.000% | 1401×164 | `derived/ccho-2022-official-2-solutions/q05-solution-02.webp` |
| `ccho-2022-preliminary-2-q6` | solution | 5 | 0.000% | 1401×162 | `derived/ccho-2022-official-2-solutions/q06-solution-02.webp` |
| `ccho-2022-preliminary-2-q7` | solution | 6 | 0.000% | 1401×163 | `derived/ccho-2022-official-2-solutions/q07-solution-02.webp` |
| `ccho-2023-preliminary-1-q4` | solution | 4 | 0.000% | 1401×162 | `derived/ccho-2023-official-1-solutions/q04-solution-02.webp` |
| `ccho-2023-preliminary-1-q9` | problem | 6 | 0.000% | 1400×162 | `derived/ccho-2023-official-1-problems/q09-problem-02.webp` |
| `ccho-2023-preliminary-1-q9` | solution | 11 | 0.000% | 1401×163 | `derived/ccho-2023-official-1-solutions/q09-solution-03.webp` |
| `ccho-2024-preliminary-1-q2` | solution | 3 | 0.000% | 1400×164 | `derived/ccho-2024-official-1-solutions/q02-solution-02.webp` |
| `ccho-2024-preliminary-1-q3` | solution | 5 | 0.000% | 1400×202 | `derived/ccho-2024-official-1-solutions/q03-solution-03.webp` |
| `ccho-2024-preliminary-1-q5` | solution | 8 | 0.000% | 1400×164 | `derived/ccho-2024-official-1-solutions/q05-solution-03.webp` |
| `ccho-2024-preliminary-1-q7` | solution | 11 | 0.000% | 1400×164 | `derived/ccho-2024-official-1-solutions/q07-solution-03.webp` |
| `ccho-2024-preliminary-1-q8` | problem | 7 | 0.000% | 1400×163 | `derived/ccho-2024-official-1-problems/q08-problem-02.webp` |
| `ccho-2024-preliminary-1-q8` | solution | 12 | 0.000% | 1400×164 | `derived/ccho-2024-official-1-solutions/q08-solution-02.webp` |
| `ccho-2024-preliminary-1-q9` | problem | 8 | 0.000% | 1400×164 | `derived/ccho-2024-official-1-problems/q09-problem-02.webp` |
| `ccho-2024-preliminary-1-q9` | solution | 14 | 0.000% | 1400×164 | `derived/ccho-2024-official-1-solutions/q09-solution-03.webp` |
| `ccho-2025-preliminary-1-q3` | problem | 3 | 0.000% | 1400×164 | `derived/ccho-2025-official-1-problems/q03-problem-02.webp` |
| `ccho-2026-preliminary-1-q1` | solution | 2 | 0.000% | 1600×194 | `derived/ccho-2026-official-1-solutions/q01-solution-02.webp` |
| `ccho-2026-preliminary-1-q2` | solution | 4 | 0.000% | 1600×194 | `derived/ccho-2026-official-1-solutions/q02-solution-03.webp` |
| `ccho-2026-preliminary-1-q8` | problem | 8 | 0.000% | 1600×193 | `derived/ccho-2026-official-1-problems/q08-problem-02.webp` |
| `ccho-2020-final-1-q5` | problem | 5 | 0.000% | 1310×143 | `derived/ccho-2020-juesai-1/q05-problem-02.webp` |
| `ccho-2020-final-2-q3` | problem | 4 | 0.000% | 1310×143 | `derived/ccho-2020-juesai-2/q03-problem-03.webp` |
| `ccho-2021-final-1-q3` | solution | 7 | 0.000% | 1310×154 | `derived/ccho-2021-juesai-grading-1/q03-solution-04.webp` |
| `ccho-2021-final-1-q4` | solution | 9 | 0.000% | 1310×1853 | `derived/ccho-2021-juesai-grading-1/q04-solution-03.webp` |
| `ccho-2021-final-1-q4` | solution | 10 | 0.000% | 1310×154 | `derived/ccho-2021-juesai-grading-1/q04-solution-04.webp` |
| `ccho-2021-final-2-q3` | solution | 8 | 0.000% | 1310×154 | `derived/ccho-2021-juesai-grading-2/q03-solution-05.webp` |
| `ccho-2022-final-1-q3` | problem | 2 | 0.000% | 1310×143 | `derived/ccho-2022-juesai-1/q03-problem-02.webp` |
| `ccho-2022-final-1-q5` | problem | 4 | 0.000% | 1310×143 | `derived/ccho-2022-juesai-1/q05-problem-03.webp` |
| `ccho-2024-final-2-q8` | problem | 11 | 0.000% | 1600×80 | `derived/ccho-2024-final-theory-2/q08-problem-02.webp` |
| `ccho-2026-final-q4` | problem | 7 | 0.000% | 1600×219 | `derived/ccho-2026-final-theory/q04-problem-03.webp` |
| `ccho-2026-final-q5` | solution | 30 | 0.000% | 1266×21 | `derived/ccho-2026-final-theory/q05-solution-04.webp` |
| `ccho-2026-final-q6` | problem | 11 | 0.000% | 1600×225 | `derived/ccho-2026-final-theory/q06-problem-03.webp` |
| `ccho-2026-final-q7` | problem | 12 | 0.000% | 1600×243 | `derived/ccho-2026-final-theory/q07-problem-02.webp` |

## 2. 疑似顶部截断或上题残行侵入

| 题号 | 类别 | 页码 | 顶边 3px 暗像素 | 路径 |
|---|---|---:|---:|---|
| `ccho-2020-final-1-q1` | problem | 1 | 9.95% | `derived/ccho-2020-juesai-1/q01-problem-01.webp` |
| `ccho-2020-final-1-q3` | problem | 2 | 8.96% | `derived/ccho-2020-juesai-1/q03-problem-01.webp` |
| `ccho-2020-final-1-q4` | problem | 3 | 9.62% | `derived/ccho-2020-juesai-1/q04-problem-01.webp` |
| `ccho-2020-final-1-q5` | problem | 4 | 4.48% | `derived/ccho-2020-juesai-1/q05-problem-01.webp` |
| `ccho-2020-final-1-q7` | problem | 6 | 1.68% | `derived/ccho-2020-juesai-1/q07-problem-01.webp` |
| `ccho-2020-final-2-q1` | problem | 1 | 10.71% | `derived/ccho-2020-juesai-2/q01-problem-01.webp` |
| `ccho-2020-final-2-q5` | problem | 4 | 19.01% | `derived/ccho-2020-juesai-2/q05-problem-01.webp` |
| `ccho-2020-final-2-q6` | problem | 5 | 14.96% | `derived/ccho-2020-juesai-2/q06-problem-01.webp` |
| `ccho-2020-final-2-q7` | problem | 5 | 7.61% | `derived/ccho-2020-juesai-2/q07-problem-01.webp` |
| `ccho-2021-final-1-q1` | problem | 1 | 10.20% | `derived/ccho-2021-juesai-1/q01-problem-01.webp` |
| `ccho-2021-final-1-q2` | problem | 1 | 21.27% | `derived/ccho-2021-juesai-1/q02-problem-01.webp` |
| `ccho-2021-final-1-q4` | problem | 3 | 6.82% | `derived/ccho-2021-juesai-1/q04-problem-01.webp` |
| `ccho-2021-final-1-q5` | problem | 4 | 1.58% | `derived/ccho-2021-juesai-1/q05-problem-01.webp` |
| `ccho-2021-final-1-q6` | problem | 5 | 1.68% | `derived/ccho-2021-juesai-1/q06-problem-01.webp` |
| `ccho-2021-final-1-q7` | problem | 6 | 2.52% | `derived/ccho-2021-juesai-1/q07-problem-01.webp` |
| `ccho-2021-final-1-q8` | problem | 7 | 12.42% | `derived/ccho-2021-juesai-1/q08-problem-01.webp` |
| `ccho-2021-final-2-q1` | problem | 1 | 10.41% | `derived/ccho-2021-juesai-2/q01-problem-01.webp` |
| `ccho-2021-final-2-q2` | problem | 1 | 9.13% | `derived/ccho-2021-juesai-2/q02-problem-01.webp` |
| `ccho-2021-final-2-q3` | problem | 2 | 15.42% | `derived/ccho-2021-juesai-2/q03-problem-01.webp` |
| `ccho-2021-final-2-q4` | problem | 4 | 2.09% | `derived/ccho-2021-juesai-2/q04-problem-01.webp` |
| `ccho-2021-final-2-q5` | problem | 5 | 4.63% | `derived/ccho-2021-juesai-2/q05-problem-01.webp` |
| `ccho-2021-final-2-q6` | problem | 6 | 15.52% | `derived/ccho-2021-juesai-2/q06-problem-01.webp` |
| `ccho-2021-final-2-q8` | problem | 8 | 9.69% | `derived/ccho-2021-juesai-2/q08-problem-01.webp` |
| `ccho-2022-final-1-q1` | problem | 1 | 10.31% | `derived/ccho-2022-juesai-1/q01-problem-01.webp` |
| `ccho-2022-final-1-q2` | problem | 1 | 11.78% | `derived/ccho-2022-juesai-1/q02-problem-01.webp` |
| `ccho-2022-final-1-q3` | problem | 1 | 10.64% | `derived/ccho-2022-juesai-1/q03-problem-01.webp` |
| `ccho-2022-final-1-q5` | problem | 2 | 4.91% | `derived/ccho-2022-juesai-1/q05-problem-01.webp` |
| `ccho-2022-final-1-q7` | problem | 5 | 15.01% | `derived/ccho-2022-juesai-1/q07-problem-01.webp` |
| `ccho-2022-final-1-q8` | problem | 6 | 9.77% | `derived/ccho-2022-juesai-1/q08-problem-01.webp` |
| `ccho-2022-final-1-q9` | problem | 7 | 14.38% | `derived/ccho-2022-juesai-1/q09-problem-01.webp` |
| `ccho-2022-final-2-q1` | problem | 1 | 10.66% | `derived/ccho-2022-juesai-2/q01-problem-01.webp` |
| `ccho-2022-final-2-q2` | problem | 1 | 11.86% | `derived/ccho-2022-juesai-2/q02-problem-01.webp` |
| `ccho-2022-final-2-q3` | problem | 1 | 12.42% | `derived/ccho-2022-juesai-2/q03-problem-01.webp` |
| `ccho-2022-final-2-q4` | problem | 2 | 10.36% | `derived/ccho-2022-juesai-2/q04-problem-01.webp` |
| `ccho-2022-final-2-q5` | problem | 3 | 10.41% | `derived/ccho-2022-juesai-2/q05-problem-01.webp` |
| `ccho-2022-final-2-q6` | problem | 4 | 12.67% | `derived/ccho-2022-juesai-2/q06-problem-01.webp` |
| `ccho-2022-final-2-q7` | problem | 4 | 7.20% | `derived/ccho-2022-juesai-2/q07-problem-01.webp` |
| `ccho-2022-final-2-q9` | problem | 6 | 6.82% | `derived/ccho-2022-juesai-2/q09-problem-01.webp` |
| `ccho-2023-final-1-q1` | problem | 1 | 11.09% | `derived/ccho-2023-juesai-1/q01-problem-01.webp` |
| `ccho-2023-final-1-q2` | problem | 1 | 11.83% | `derived/ccho-2023-juesai-1/q02-problem-01.webp` |
| `ccho-2023-final-1-q3` | problem | 2 | 18.35% | `derived/ccho-2023-juesai-1/q03-problem-01.webp` |
| `ccho-2023-final-1-q4` | problem | 3 | 20.64% | `derived/ccho-2023-juesai-1/q04-problem-01.webp` |
| `ccho-2023-final-1-q5` | problem | 4 | 3.49% | `derived/ccho-2023-juesai-1/q05-problem-01.webp` |
| `ccho-2023-final-1-q6` | problem | 5 | 1.78% | `derived/ccho-2023-juesai-1/q06-problem-01.webp` |
| `ccho-2023-final-1-q7` | problem | 6 | 2.57% | `derived/ccho-2023-juesai-1/q07-problem-01.webp` |
| `ccho-2023-final-1-q10` | problem | 9 | 5.04% | `derived/ccho-2023-juesai-1/q10-problem-01.webp` |
| `ccho-2023-final-1-q11` | problem | 10 | 11.04% | `derived/ccho-2023-juesai-1/q11-problem-01.webp` |
| `ccho-2023-final-1-q12` | problem | 11 | 14.45% | `derived/ccho-2023-juesai-1/q12-problem-01.webp` |
| `ccho-2023-final-2-q1` | problem | 1 | 9.39% | `derived/ccho-2023-juesai-2/q01-problem-01.webp` |
| `ccho-2023-final-2-q3` | problem | 3 | 15.42% | `derived/ccho-2023-juesai-2/q03-problem-01.webp` |
| `ccho-2023-final-2-q4` | problem | 5 | 3.79% | `derived/ccho-2023-juesai-2/q04-problem-01.webp` |
| `ccho-2023-final-2-q5` | problem | 5 | 16.87% | `derived/ccho-2023-juesai-2/q05-problem-01.webp` |
| `ccho-2023-final-2-q6` | problem | 6 | 21.91% | `derived/ccho-2023-juesai-2/q06-problem-01.webp` |
| `ccho-2023-final-2-q7` | problem | 8 | 18.98% | `derived/ccho-2023-juesai-2/q07-problem-01.webp` |
| `ccho-2023-final-2-q8` | problem | 9 | 11.55% | `derived/ccho-2023-juesai-2/q08-problem-01.webp` |
| `ccho-2023-final-2-q9` | problem | 10 | 2.62% | `derived/ccho-2023-juesai-2/q09-problem-01.webp` |
| `ccho-2024-final-1-q1` | solution | 1 | 10.69% | `derived/ccho-2024-juesai-1-guide/q01-solution-01.webp` |
| `ccho-2024-final-1-q2` | problem | 3 | 10.10% | `derived/ccho-2024-final-theory-1/q02-problem-01.webp` |
| `ccho-2024-final-1-q3` | problem | 4 | 11.85% | `derived/ccho-2024-final-theory-1/q03-problem-01.webp` |
| `ccho-2024-final-1-q6` | problem | 9 | 2.39% | `derived/ccho-2024-final-theory-1/q06-problem-01.webp` |
| `ccho-2024-final-1-q8` | problem | 13 | 2.22% | `derived/ccho-2024-final-theory-1/q08-problem-01.webp` |
| `ccho-2024-final-1-q10` | problem | 15 | 30.76% | `derived/ccho-2024-final-theory-1/q10-problem-01.webp` |
| `ccho-2024-final-2-q1` | solution | 1 | 9.77% | `derived/ccho-2024-juesai-2-guide/q01-solution-01.webp` |
| `ccho-2025-final-1-q2` | problem | 2 | 10.41% | `derived/ccho-2025-final-theory-1/q02-problem-03.webp` |
| `ccho-2025-final-1-q4` | problem | 8 | 64.96% | `derived/ccho-2025-final-theory-1/q04-problem-11.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 1.90% | `derived/ccho-2025-final-theory-1/q08-problem-06.webp` |

## 3. 疑似底部截断

| 题号 | 类别 | 页码 | 底边 3px 暗像素 | 路径 |
|---|---|---:|---:|---|
| `ccho-2020-final-1-q2` | problem | 2 | 10.28% | `derived/ccho-2020-juesai-1/q02-problem-02.webp` |
| `ccho-2020-final-1-q3` | problem | 3 | 12.24% | `derived/ccho-2020-juesai-1/q03-problem-02.webp` |
| `ccho-2020-final-1-q4` | problem | 4 | 4.89% | `derived/ccho-2020-juesai-1/q04-problem-02.webp` |
| `ccho-2020-final-2-q4` | problem | 4 | 19.59% | `derived/ccho-2020-juesai-2/q04-problem-01.webp` |
| `ccho-2020-final-2-q5` | problem | 5 | 14.55% | `derived/ccho-2020-juesai-2/q05-problem-02.webp` |
| `ccho-2020-final-2-q6` | problem | 5 | 7.68% | `derived/ccho-2020-juesai-2/q06-problem-01.webp` |
| `ccho-2021-final-1-q1` | problem | 1 | 24.83% | `derived/ccho-2021-juesai-1/q01-problem-01.webp` |
| `ccho-2021-final-1-q3` | problem | 3 | 8.09% | `derived/ccho-2021-juesai-1/q03-problem-02.webp` |
| `ccho-2021-final-1-q5` | problem | 5 | 1.76% | `derived/ccho-2021-juesai-1/q05-problem-02.webp` |
| `ccho-2021-final-1-q6` | problem | 6 | 2.47% | `derived/ccho-2021-juesai-1/q06-problem-02.webp` |
| `ccho-2021-final-1-q7` | problem | 7 | 15.62% | `derived/ccho-2021-juesai-1/q07-problem-02.webp` |
| `ccho-2021-final-2-q1` | problem | 1 | 10.23% | `derived/ccho-2021-juesai-2/q01-problem-01.webp` |
| `ccho-2021-final-2-q2` | problem | 2 | 18.70% | `derived/ccho-2021-juesai-2/q02-problem-02.webp` |
| `ccho-2021-final-2-q3` | problem | 4 | 2.19% | `derived/ccho-2021-juesai-2/q03-problem-03.webp` |
| `ccho-2021-final-2-q4` | problem | 5 | 4.89% | `derived/ccho-2021-juesai-2/q04-problem-02.webp` |
| `ccho-2021-final-2-q5` | problem | 6 | 19.06% | `derived/ccho-2021-juesai-2/q05-problem-02.webp` |
| `ccho-2021-final-2-q7` | problem | 8 | 11.48% | `derived/ccho-2021-juesai-2/q07-problem-03.webp` |
| `ccho-2022-final-1-q1` | problem | 1 | 11.93% | `derived/ccho-2022-juesai-1/q01-problem-01.webp` |
| `ccho-2022-final-1-q2` | problem | 1 | 12.60% | `derived/ccho-2022-juesai-1/q02-problem-01.webp` |
| `ccho-2022-final-1-q4` | problem | 2 | 4.78% | `derived/ccho-2022-juesai-1/q04-problem-01.webp` |
| `ccho-2022-final-1-q6` | problem | 5 | 16.06% | `derived/ccho-2022-juesai-1/q06-problem-02.webp` |
| `ccho-2022-final-1-q7` | problem | 6 | 10.53% | `derived/ccho-2022-juesai-1/q07-problem-02.webp` |
| `ccho-2022-final-1-q8` | problem | 7 | 16.67% | `derived/ccho-2022-juesai-1/q08-problem-02.webp` |
| `ccho-2022-final-2-q1` | problem | 1 | 12.65% | `derived/ccho-2022-juesai-2/q01-problem-01.webp` |
| `ccho-2022-final-2-q2` | problem | 1 | 13.56% | `derived/ccho-2022-juesai-2/q02-problem-01.webp` |
| `ccho-2022-final-2-q3` | problem | 2 | 11.40% | `derived/ccho-2022-juesai-2/q03-problem-02.webp` |
| `ccho-2022-final-2-q4` | problem | 3 | 10.00% | `derived/ccho-2022-juesai-2/q04-problem-02.webp` |
| `ccho-2022-final-2-q5` | problem | 4 | 13.64% | `derived/ccho-2022-juesai-2/q05-problem-02.webp` |
| `ccho-2022-final-2-q6` | problem | 4 | 7.84% | `derived/ccho-2022-juesai-2/q06-problem-01.webp` |
| `ccho-2022-final-2-q8` | problem | 6 | 7.10% | `derived/ccho-2022-juesai-2/q08-problem-02.webp` |
| `ccho-2022-final-2-q9` | problem | 7 | 1.50% | `derived/ccho-2022-juesai-2/q09-problem-02.webp` |
| `ccho-2023-final-1-q1` | problem | 1 | 12.98% | `derived/ccho-2023-juesai-1/q01-problem-01.webp` |
| `ccho-2023-final-1-q2` | problem | 2 | 19.08% | `derived/ccho-2023-juesai-1/q02-problem-02.webp` |
| `ccho-2023-final-1-q3` | problem | 3 | 21.04% | `derived/ccho-2023-juesai-1/q03-problem-02.webp` |
| `ccho-2023-final-1-q4` | problem | 4 | 3.87% | `derived/ccho-2023-juesai-1/q04-problem-02.webp` |
| `ccho-2023-final-1-q5` | problem | 5 | 2.04% | `derived/ccho-2023-juesai-1/q05-problem-02.webp` |
| `ccho-2023-final-1-q6` | problem | 6 | 2.72% | `derived/ccho-2023-juesai-1/q06-problem-02.webp` |
| `ccho-2023-final-1-q9` | problem | 9 | 5.22% | `derived/ccho-2023-juesai-1/q09-problem-02.webp` |
| `ccho-2023-final-1-q10` | problem | 10 | 12.65% | `derived/ccho-2023-juesai-1/q10-problem-02.webp` |
| `ccho-2023-final-1-q11` | problem | 11 | 17.07% | `derived/ccho-2023-juesai-1/q11-problem-02.webp` |
| `ccho-2023-final-2-q2` | problem | 3 | 15.98% | `derived/ccho-2023-juesai-2/q02-problem-02.webp` |
| `ccho-2023-final-2-q3` | problem | 5 | 3.82% | `derived/ccho-2023-juesai-2/q03-problem-03.webp` |
| `ccho-2023-final-2-q4` | problem | 5 | 15.93% | `derived/ccho-2023-juesai-2/q04-problem-01.webp` |
| `ccho-2023-final-2-q5` | problem | 6 | 23.87% | `derived/ccho-2023-juesai-2/q05-problem-02.webp` |
| `ccho-2023-final-2-q6` | problem | 8 | 20.13% | `derived/ccho-2023-juesai-2/q06-problem-03.webp` |
| `ccho-2023-final-2-q7` | problem | 9 | 10.53% | `derived/ccho-2023-juesai-2/q07-problem-02.webp` |
| `ccho-2023-final-2-q8` | problem | 10 | 2.39% | `derived/ccho-2023-juesai-2/q08-problem-02.webp` |
| `ccho-2024-final-1-q2` | problem | 4 | 2.16% | `derived/ccho-2024-final-theory-1/q02-problem-02.webp` |
| `ccho-2024-final-1-q5` | problem | 9 | 32.28% | `derived/ccho-2024-final-theory-1/q05-problem-03.webp` |
| `ccho-2024-final-1-q7` | problem | 13 | 19.38% | `derived/ccho-2024-final-theory-1/q07-problem-03.webp` |
| `ccho-2024-final-1-q9` | problem | 14 | 4.73% | `derived/ccho-2024-final-theory-1/q09-problem-01.webp` |
| `ccho-2024-final-1-q9` | problem | 15 | 13.25% | `derived/ccho-2024-final-theory-1/q09-problem-02.webp` |
| `ccho-2025-final-1-q1` | problem | 1 | 4.62% | `derived/ccho-2025-final-theory-1/q01-problem-01.webp` |
| `ccho-2025-final-1-q4` | problem | 8 | 33.58% | `derived/ccho-2025-final-theory-1/q04-problem-07.webp` |
| `ccho-2025-final-1-q4` | problem | 8 | 8.63% | `derived/ccho-2025-final-theory-1/q04-problem-08.webp` |
| `ccho-2025-final-1-q4` | problem | 8 | 32.97% | `derived/ccho-2025-final-theory-1/q04-problem-11.webp` |
| `ccho-2025-final-1-q5` | problem | 10 | 5.46% | `derived/ccho-2025-final-theory-1/q05-problem-02.webp` |
| `ccho-2025-final-1-q6` | problem | 14 | 3.17% | `derived/ccho-2025-final-theory-1/q06-problem-02.webp` |
| `ccho-2025-final-1-q6` | problem | 14 | 1.99% | `derived/ccho-2025-final-theory-1/q06-problem-03.webp` |
| `ccho-2025-final-1-q6` | problem | 16 | 15.08% | `derived/ccho-2025-final-theory-1/q06-problem-12.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 1.75% | `derived/ccho-2025-final-theory-1/q08-problem-01.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 1.75% | `derived/ccho-2025-final-theory-1/q08-problem-02.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 21.81% | `derived/ccho-2025-final-theory-1/q08-problem-03.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 6.85% | `derived/ccho-2025-final-theory-1/q08-problem-04.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 3.44% | `derived/ccho-2025-final-theory-1/q08-problem-05.webp` |
| `ccho-2025-final-1-q8` | problem | 18 | 21.06% | `derived/ccho-2025-final-theory-1/q08-problem-06.webp` |
| `ccho-2025-final-1-q8` | problem | 19 | 3.59% | `derived/ccho-2025-final-theory-1/q08-problem-08.webp` |
| `ccho-2025-final-1-q8` | problem | 19 | 4.01% | `derived/ccho-2025-final-theory-1/q08-problem-09.webp` |
| `ccho-2025-final-1-q10` | problem | 22 | 4.37% | `derived/ccho-2025-final-theory-1/q10-problem-01.webp` |
| `ccho-2025-final-1-q10` | problem | 23 | 3.59% | `derived/ccho-2025-final-theory-1/q10-problem-04.webp` |

## 4. 极窄切片与高碎片化统计（按卷汇总）

### 极窄切片（`< 45 pt`）按卷计数

- `ccho-2024-final-1`：**2** 张
- `ccho-2025-final-1`：**35** 张
- `ccho-2026-final`：**1** 张
- `ccho-2026-preliminary-1`：**1** 张

### 单题单侧切片 `>= 8` 张

- `ccho-2025-final-1-q2` (problem)：9 张
- `ccho-2025-final-1-q3` (problem)：10 张
- `ccho-2025-final-1-q4` (problem)：13 张
- `ccho-2025-final-1-q5` (problem)：12 张
- `ccho-2025-final-1-q6` (problem)：13 张
- `ccho-2025-final-1-q8` (problem)：10 张
- `ccho-2025-final-1-q9` (problem)：10 张
- `ccho-2025-final-1-q10` (problem)：15 张
