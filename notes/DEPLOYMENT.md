# 构建、发布与跨设备恢复

## 两个发布渠道

- [GitHub Pages](https://owen-liuyuxuan.github.io/chemistry_competitions/)：公开静态站，以 GitHub `main` 的成功部署为准。
- [ChatGPT Sites](https://owen-chemistry-atlas.owenyxliu.chatgpt.site/)：独立发布渠道，访问范围由 Sites 管理；推送 GitHub 不会更新 Sites。
- [教学修订 PR #1](https://github.com/Owen-Liuyuxuan/chemistry_competitions/pull/1)：分支 `feat/teaching-audit-and-guide-pilot`。

两站版本可能不同，不能由一个站点可访问推断另一个已更新。GitHub Pages 实际源提交可查询站内 `data/build.json`（引入此文件后的版本），并与 Actions 的成功运行比较。

## 在另一台电脑恢复

安装 Git、Python 3.10+（CI 使用 3.11）、Node.js（仅用于 JS 语法检查）。克隆无需 Git LFS、私有令牌或原站登录。

```bash
git clone https://github.com/Owen-Liuyuxuan/chemistry_competitions.git
cd chemistry_competitions
python -m venv .venv
```

Windows PowerShell 使用 `.venv/Scripts/python.exe` 作为下列 `python`；Linux/macOS 使用 `.venv/bin/python`。也可先激活虚拟环境。

```bash
python -m pip install -r requirements.txt
python scripts/teaching_progress.py --output output/progress.json
python scripts/audit_guides.py --output output/guide-audit.json
python scripts/build_site.py
python scripts/verify.py
node --check web/app.js
python -m http.server 8080 --directory dist
```

打开 <http://localhost:8080/>。常规构建只读取已归档材料，不需重新抓取竞赛官网，不需 OCR 或前端依赖安装。`dist/` 可整体复制至其他静态主机；使用 HTTP 服务阅读，不直接双击 HTML。

若继续尚未合并的修订，先切换工作分支：

```bash
git fetch origin
git switch --track origin/feat/teaching-audit-and-guide-pilot
```

已有本地分支时用 `git switch feat/teaching-audit-and-guide-pilot`，再 `git pull --ff-only`。切换前保存本地改动。806 是题目总数；已冻结复核数与学生讲义数为不同指标，以进度脚本为准。

若 PR #1 已合并，继续工作时直接更新 `main` 并新开工作分支，例如：

```bash
git switch main
git pull --ff-only
git switch -c codex/teaching-followup
```

原 PR 分支保留本轮提交历史，不作为已关闭 PR 的新工作入口。

## 仓库中保留什么

| 路径 | 接续用途 |
|---|---|
| `originals/`、`research/` | 原始 PDF、来源、缺口、人工切分依据及研究记录 |
| `catalog/`、`catalog/pages/` | 逐题题答关系、定位缓存、来源指纹 |
| `derived/` | 已核验 WebP，直接构建避免依赖 OCR |
| `catalog/teaching/blind/` | 阅读答案前冻结的独立推导 |
| `catalog/teaching/review/`、`followup/` | 初次及后续参考对照、订正、来源指纹 |
| `catalog/teaching/guide/` | 合并订正后的学生讲义，可持续修订 |
| `notes/`、`CONTRIBUTING.md` | 缺口、审查记录、教学规范、操作说明 |
| `scripts/`、`.github/workflows/` | 构建工具与 CI 发布入口 |

`dist/` 为可重建产物，`output/` 是临时报告、题包和草稿，`sites/` 是独立 Sites 同步目录；三者均不提交。切换设备前将完成讲义保存到 `catalog/teaching/guide/` 并提交推送，不把唯一工作副本留在 `output/`。未完成稿需要另行移交或明确标为草稿，不能冒充已冻结记录。

历史记录与原件、切片由哈希关联。修订讲义时保留这些历史文件，按 [教学规范](TEACHING_STYLE_GUIDE.md) 修改 `guide` 层；缺页、参考错误、未解小问继续显式说明。题包重建与冻结流程见 [维护说明](../CONTRIBUTING.md)。

## GitHub Pages 发布

`.github/workflows/pages.yml` 在推送 `main` 后自动安装依赖、构建、校验并上传 `dist/`，通过 OIDC 部署，无需 PAT 或部署密钥。Pages 设置为 **GitHub Actions**，生产环境 `github-pages` 只允许 `main`。

1. 在修订分支完成检查，提交推送，保留 PR 可审查的历史。
2. 将审查完成的 PR 合并到 `main`，自动触发生产工作流。
3. 在 Actions 确认 `Build and deploy Chemistry Atlas` 结论为 `success`，提交与目标一致。
4. 在线核对 `data/build.json`、`data/teaching.json`、代表性切片与原卷。缓存未更新时重新请求再判断。

有 GitHub CLI 时可查询：

```bash
gh run list --repo Owen-Liuyuxuan/chemistry_competitions --workflow pages.yml --limit 5
gh api repos/Owen-Liuyuxuan/chemistry_competitions/pages
```

必要时对 `main` 手动重新运行。其他分支的生产发布会受分支限制，不为方便发布取消保护。回退时对 `main` 创建 revert 提交再推送，由相同工作流重建，避免强推覆盖历史。

## ChatGPT Sites 的独立维护

现有项目 ID 为 `appgprj_6afac980b5408191a45b3f1421d05103`。通过 Sites 工具读取并复用身份及访问范围，不新建同名 Site 代替更新。源码同步、保存版本和部署是独立步骤。凭证只在会话中使用，不能提交仓库。

本仓库足以独立构建 GitHub Pages，不依赖 Sites 源码服务、登录状态或本地同步目录。GitHub 发布不改变 Sites 访问权限。
