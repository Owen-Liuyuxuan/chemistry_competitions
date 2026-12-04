# 维护资料

1. 在research对应地区resources.json新增来源，记录实际比赛年、阶段、kind、authority、landing_url、source_url、下载状态。不能仅靠文件名判断年份和题/答。
2. 下载PDF后核验封面、正文、页数，错误HTML不能保存为PDF。保留实际mirror_url、源文件版本及访问限制，不覆盖原件。
3. `catalog/pages/`保存原生文本或OCR定位数据；`research/*/*hints.json`是可审查切分依据。页码从1开始，坐标为PDF point。双栏、共享题干、实验设备页须显式segments；有空白答题册须显式end_page/end_y。
4. 题面和答案按相同赛事、年、场次、题号核对。未获取、未发布、取消、非年度、开放项目分别标记。不得自动将combined整个文件当作每题答案。
5. 用`python3 scripts/build_catalog.py`重建切片与目录，用`python3 scripts/build_site.py`构建网页，再执行`python3 scripts/verify.py`和`node --check web/app.js`。每次调整坐标需删除对应derived文件后重建，并视觉检查边界。
6. 原图归档初赛由`scripts/collect_china.py`处理，国决来源由`scripts/collect_finals.py`处理。国外探索脚本存在中间状态，常规补档应用主来源清单，避免从探索脚本重置人工纠错记录。

## 逐题盲解与教学拆解

1. 主代理用 `python scripts/teaching_packets.py <批次> blind <卷ID> <首题> <末题>` 导出仅含题面的材料。解题代理只查阅 `output/teaching/<批次>/blind/` 下的题面材料，并将推导写入该目录的 `submission.json`。按小问记录遇到的切片缺失、假设和未解之处。
2. 主代理检查题号、图文完整性与推导后，用 `python scripts/teaching.py blind <批次> <代理>` 冻结原始推导。只有冻结同一批题号后，`teaching_packets.py` 才允许生成 `review` 阶段的参考材料。
3. 代理在 `review/submission.json` 中逐题核对关键结果和推导路径，写下易错点、课堂讲解要点和核查依据。无配对答案时保留缺口，并独立检验推导。开放设计任务依据任务书约束和验证指标审查。
4. 主代理抽查化学结论、原件出处和差异分类，再用 `python scripts/teaching.py review <批次> <代理>` 冻结对照记录。构建时校验源切片指纹、题号覆盖及盲解文件哈希，并将记录装入 `dist/data/teaching.json`。

`catalog/teaching/blind/` 与 `catalog/teaching/review/` 保存阶段快照。阶段间的订正记在对照记录中。图像切片调整后，构建会指出关联快照，以便复核受影响的推导。

切分题面时保留完整小问，卷末文献、致谢和评分材料只随原卷存档。若盲包透露解答，应停用该包并记录影响范围。修复后，由未接触相关解答的代理重做受影响题目。

用 `python scripts/teaching_progress.py` 查看各竞赛的已冻结盲解、已冻结对照和按卷待办。在线补充答案登记在 `catalog/teaching/external-references.json`，逐题对照写入对应页码，原卷撤题记录其状态。

用 `python scripts/prepare_teaching_batches.py` 为待盲解题生成题包。脚本复用现有题包，并写出 `output/teaching/ready.json`，可由题号查找批次。题答仍共用切片的题会列入待分切清单。

## 补充复核与跨电脑接续

`catalog/teaching/followup/` 保存后得评分的复核。每题引用初次复核文件名与 SHA-256，来源原件同时记录路径、哈希和页数。将新评分原件提交到 `originals/` 并补来源清单，保留原盲解和初次复核。`scripts/teaching.py` 构建时核对历史和新源指纹，网页显示补充时间、页码与订正。

从新克隆的仓库运行 README 的构建命令即可复现网页。跨设备以已提交的阶段快照为准，题包可用 `teaching_packets.py` 重建。尚在 `output/` 的未冻结工作稿需要在切换设备前另行保存，完整阶段记录应先冻结并提交。

## 学生讲义修订与发布

`catalog/teaching/guide/` 是学生讲义的独立层。阅读 `notes/TEACHING_STYLE_GUIDE.md` 后，逐题将后续复核和初次对照中的订正纳入主解法，保留来源不足及未解限制；只有实际的原卷或参考错误进入 `errata`。已有历史阶段文件不随讲义润色改写。

运行 `python scripts/audit_guides.py --strict --output output/guide-audit.json` 检查已写讲义的规范并列出尚缺题号；用 `--require-complete` 检查全806题覆盖。自动检查不代替化学内容和各小问覆盖的审查。`python scripts/teaching_progress.py --output output/progress.json` 同时统计原始记录和讲义，可用于跨环境分派。

部署、独立克隆恢复、工作分支与两个站点的版本区别见 [部署与跨设备恢复](notes/DEPLOYMENT.md)。生产更新通过 `main` 的 Pages 工作流完成，PR 检查不会发布站点。
