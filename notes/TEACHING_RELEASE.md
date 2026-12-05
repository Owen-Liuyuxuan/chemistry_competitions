# 学生讲义与质量说明

学生讲义覆盖全库 **806 道题目与任务**，位于 `catalog/teaching/guide/`。网页优先显示破题思路、分步解析、易错辨析、方法迁移及原卷勘误；核实的订正直接进入主解法。

| 竞赛或任务 | 题目数 | 学生讲义 |
|---|---:|---:|
| CChO | 199 | 199 |
| IChO | 75 | 75 |
| UKChO | 39 | 39 |
| USNCO | 486 | 486 |
| 化工设计开放任务 | 7 | 7 |
| 合计 | 806 | 806 |

## 阅读结论与适用条件

每题均有讲义，其中仍有未解定的小问。对应步骤会说明原件缺页、参考待补、结构或谱图判读不足、模型冲突及未展开内容，并给出这些条件下可用的推导。补资料时以 [覆盖与缺口](COVERAGE.md) 为入口。

实验题区分官方参考编号、预期现象与实际观测；没有实测数据时保留计算式和记录要求。开放设计任务给出题书约束与分析模型，工程模拟、图纸、实验及设计验证的完成情况另行说明。

复杂结构沿用原卷编号与图示阅读。临时字母映射需要相应配图，无法唯一判定的连接或构型留在具体小问说明。

## 三道题的读法

- [CChO 2021 国决第二场第 7 题](https://owen-liuyuxuan.github.io/chemistry_competitions/#question/ccho-2021-final-2-q7)涉及多个转化。读到 α-H 条件时，把该氢标在原结构上，再追踪缺少它会影响哪一步。
- [IChO 2023 理论第 6 题](https://owen-liuyuxuan.github.io/chemistry_competitions/#question/icho-2023-theoretical-q6)有两种计数对象。先写清速率表达式统计反应位点还是生成的甲烷，再用二者的计量比换算速率常数。
- [UKChO 2026 第 3 题](https://owen-liuyuxuan.github.io/chemistry_competitions/#question/ukcho-2026-round-1-q3)可先判断水对哪一种互变异构体的稳定作用更强，再计算平衡常数。计算后的增减方向可以反查热力学循环的符号。

## 讲义与历史记录的关系

| 数据层 | 用途 | 修订方式 |
|---|---|---|
| `guide` | 学生当前使用的连贯讲解 | 合入订正后持续维护 |
| `blind` | 阅读答案前的独立推导 | 保留冻结内容与指纹 |
| `review` | 初次参考对照与问题判定 | 保留冻结内容与指纹 |
| `followup` | 新取得参考后的补充对照 | 按维护流程追加 |

仓库保留 806 份独立推导、806 份初次复核及 CChO 2020 国决第一场九题后续对照。历史推导状态为 666 条 `solved`、139 条 `partial`、1 条 `blocked`；这些状态描述答案阅读前的记录，学生讲义的当前结论以 `guide` 为准。

## 检查覆盖什么

讲义检查包括全库覆盖、字段结构、内部术语、常见套话、部分数字单位格式与重复开头。单位检查采用启发式规则，结果需要结合变量含义判断。归档校验核对来源哈希、页数、裁剪坐标、切片指纹、题答关系及静态路径。

内容审查重点包括订正是否合入、小问是否覆盖、变量与单位是否定义、结构是否与原图一致、实验数据来源及解答限制。CChO 历史抽样的依据、具体问题及后续检查项见 [教学审查](TEACHING_AUDIT.md)。自动检查覆盖数据结构与部分表达问题；化学推理、复杂结构和原卷争议仍需逐题审读。

在仓库根目录运行以下命令；Windows 使用虚拟环境内的 Python，具体写法见 [部署文档](DEPLOYMENT.md)。

```bash
python scripts/teaching_progress.py --output output/progress.json
python scripts/audit_guides.py --require-complete --output output/guide-audit.json
python scripts/build_site.py
python scripts/verify.py
node --check web/app.js
```

PR 检查与生产工作流均要求完整讲义覆盖及格式检查通过。生产版本通过站内 `data/build.json` 标识；线上与干净本地构建的比较方法见 [发布核对](DEPLOYMENT.md#核对线上版本)。

## 继续维护

1. 从 [覆盖说明](COVERAGE.md) 选择待补原件、缺页或参考，记录来源与指纹，再按 [维护说明](../CONTRIBUTING.md) 追加对照。
2. 按 [切片疑点](CROP_DEFECTS.md) 逐张确认裁剪问题；程序标记保留原图复查后再修复。
3. 对未解结构与模型冲突补充独立推导或原始证据，并把可确认的结论合入讲义。
4. 依据 [教学规范](TEACHING_STYLE_GUIDE.md) 复读同类题，检查方法迁移和符号用法的一致性。
5. 完成构建校验后提交、审查与发布；换设备前按 [接续步骤](DEPLOYMENT.md#在另一台电脑接续) 保存可复用文件。

GitHub Pages 与 ChatGPT Sites 分别发布，版本和访问范围分别核对。
