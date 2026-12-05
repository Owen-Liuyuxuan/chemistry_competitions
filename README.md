# Chemistry Atlas · 化学竞赛资料库

收录 **2020–2026 年化学竞赛原卷、参考答案与逐题讲义**。可按竞赛、年份和主题查题，结合原图阅读推导、易错点与解题方法。

[打开网页](https://owen-liuyuxuan.github.io/chemistry_competitions/) · [收录范围与缺口](notes/COVERAGE.md) · [讲义与质量说明](notes/TEACHING_RELEASE.md) · [本地运行与部署](notes/DEPLOYMENT.md) · [资料维护](CONTRIBUTING.md)

## 如何阅读

网页提供整卷档案、逐题索引、覆盖与调研三个视图。题目可按竞赛、年份、主题、参考答案状态筛选，也可搜索题名与关键词；每题有独立的分享链接。

逐题阅读器包含原题与参考答案切片、完整原卷和来源入口。学生讲义按破题思路、分步解析、易错辨析和方法迁移组织，已确认的订正合入主解法；原始独立推导与评分核查记录折叠保存，供查证推理和来源。

遇到缺页、缺图或尚未解定的小问，先读该步骤的条件说明，再结合原卷判断可用结论。实验参考现象与实际测量、开放设计分析与工程验证分别标注。OCR 用于定位和搜索，结构式以原图为准；主题标签采用词表辅助分类。

## 收录规模

| 内容 | 数量 |
|---|---:|
| 来源及状态记录 | 194 条，其中 157 条带本地原件 |
| 卷与开放任务 | 66 份：59 份竞赛卷、7 份设计任务 |
| 题目与任务 | 806 道，其中 695 道关联参考答案原件 |
| 原页图像片段 | 3215 个 |
| 学生讲义 | 806 份 |

各类题目为 CChO 199 道、IChO 75 道、UKChO 39 道、USNCO 486 道和化工设计任务 7 项。讲义覆盖、历史推导状态和参考答案关联分别统计，检查方法见 [讲义与质量说明](notes/TEACHING_RELEASE.md)。

## 资料范围

- **CChO**：2020–2026 初赛题答；2020–2024 两场国决理论、2025–2026 国决理论，以及取得的 2025、2026 实验卷。库中的“复赛”对应正式名称“中国化学奥林匹克（初赛）”；2022 年两场分开收录。
- **IChO**：2020–2026 理论题答、2023–2026 实验题答。2026 年保留独立单题原件及整卷汇编。
- **UKChO**：2020–2026 Round 1 题卷与评分标准。
- **USNCO**：2020–2026 National I/II、2022–2026 National III，选择题、大题和实验分别建档。
- **本科赛事**：化学实验竞赛及创新设计赛事资料调研；化工设计竞赛七年官方开放任务书单列。

主要资料缺口：

- CChO 2020 第一场评分扫描缺印刷末四页；2020 第二场及 2023 国决参考待补。2024 国决参考来自第三方解析，2025 理论原件为题答合编。
- CChO 2024 实验完整卷待补；2025 实验转载仅有印刷页 2–3。2025、2026 实验标准答案待补。
- 本科化学实验赛举办年为 2021、2024、2026。2024 年三篇命题教师评析已归档，完整试卷附件仍受源站验证码限制。
- USNCO 2022 National I 原附件误附地方赛答案，另收 ACS 国赛注释解答，第 44 题撤题；2024 实验第 2 题缺评分。

完整来源和逐卷限制见 [覆盖说明](notes/COVERAGE.md)、[本科调研](research/undergraduate/report.md) 与 [国外来源说明](research/foreign/README.md)。

## 本地运行与维护

需要 Git、Python 3.10+；JavaScript 语法检查另需 Node.js。

在 Linux/macOS 的 Bash 中执行：

```bash
git clone https://github.com/Owen-Liuyuxuan/chemistry_competitions.git
cd chemistry_competitions
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_site.py
.venv/bin/python -m http.server 8080 --directory dist
```

打开 <http://localhost:8080/>。Windows PowerShell 命令、校验、换设备接续和发布步骤见 [部署文档](notes/DEPLOYMENT.md)。网页为静态文件，`dist/` 可整体复制至静态主机；通过 HTTP 服务打开可正常加载数据。

| 路径 | 用途 |
|---|---|
| `originals/` | 原始 PDF、原图及无损汇编 |
| `research/` | 来源、缺口及人工切分依据 |
| `catalog/`、`catalog/pages/` | 题答关系、页码坐标、来源指纹与定位缓存 |
| `derived/` | 逐题 WebP 切片 |
| `catalog/teaching/guide/` | 可持续修订的学生讲义 |
| `catalog/teaching/blind/`、`review/`、`followup/` | 冻结的独立推导、初次及后续参考对照 |
| `web/`、`scripts/` | 前端源码及采集、构建、校验工具 |
| `.github/workflows/` | PR 检查与 GitHub Pages 发布 |

补资料或修改切分前阅读 [维护说明](CONTRIBUTING.md)；修订讲义时使用 [教学规范](notes/TEACHING_STYLE_GUIDE.md)。当前构建使用已提交原件和切片，源站暂时不可用时仍可重建。

项目参考 [Physics Atlas](https://github.com/Owen-Liuyuxuan/physics_competitions) 的资料组织方式。

## 来源与权利

竞赛试题、答案及期刊文章版权归原主办方、作者或出版社。原件及权利声明保留，来源记录包含发布页、实际镜像地址、采集日期与 SHA-256。第三方重排和解析单独标注，使用与再分发须遵循相应原件要求。
