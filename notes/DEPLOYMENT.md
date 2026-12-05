# 构建、发布与跨设备接续

## 选择发布渠道

| 渠道 | 地址 | 更新入口 |
|---|---|---|
| GitHub Pages | [Chemistry Atlas](https://owen-liuyuxuan.github.io/chemistry_competitions/) | `main` 上的 Pages 工作流 |
| ChatGPT Sites | [Chemistry Atlas on Sites](https://owen-chemistry-atlas.owenyxliu.chatgpt.site/) | Sites 项目独立同步并部署 |

两站分别维护版本与访问范围。GitHub Pages 的源提交见站内 `data/build.json`，与 Actions 的成功运行提交对应；Sites 版本从其项目记录查询。

## 在另一台电脑接续

客户端需要 Git、Python 3.10+ 和 Node.js。CI 使用 Python 3.11、Node.js 22。仓库包含本地构建所需的原件、切片及定位缓存，常规构建可直接读取它们。

### 取回源码

在准备存放仓库的客户端目录中执行以下命令，适用于 PowerShell 或 Bash：

```text
git clone https://github.com/Owen-Liuyuxuan/chemistry_competitions.git
cd chemistry_competitions
git status --short
git log -1 --oneline
```

已有仓库时先保存本地改动，再更新目标分支。教学修订曾使用 [PR #1](https://github.com/Owen-Liuyuxuan/chemistry_competitions/pull/1) 的 `feat/teaching-audit-and-guide-pilot` 分支；接续该修订前查看 PR 状态。有 GitHub CLI 时可运行：

```text
gh pr view 1 --repo Owen-Liuyuxuan/chemistry_competitions --json state,headRefName,mergeCommit
git fetch origin
```

PR 尚未合并、且本地没有同名分支时：

```text
git switch --track origin/feat/teaching-audit-and-guide-pilot
```

已有该分支则运行 `git switch feat/teaching-audit-and-guide-pilot`，再运行 `git pull --ff-only`。

PR 已合并时，从最新生产源码新建工作分支：

```text
git switch main
git pull --ff-only
git switch -c codex/teaching-followup
```

分支名示例 `codex/teaching-followup` 须在本地尚未存在；已有后续分支时切换至对应分支。

### Windows PowerShell：安装与预览

以下命令均在客户端仓库根目录执行。直接调用虚拟环境 Python，可避免激活脚本的执行策略差异。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/teaching_progress.py --output output/progress.json
.\.venv\Scripts\python.exe scripts/audit_guides.py --require-complete --output output/guide-audit.json
.\.venv\Scripts\python.exe scripts/build_site.py
.\.venv\Scripts\python.exe scripts/verify.py
node --check web/app.js
.\.venv\Scripts\python.exe -m http.server 8080 --directory dist
```

### Linux/macOS Bash：安装与预览

以下命令同样在客户端仓库根目录执行：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/teaching_progress.py --output output/progress.json
.venv/bin/python scripts/audit_guides.py --require-complete --output output/guide-audit.json
.venv/bin/python scripts/build_site.py
.venv/bin/python scripts/verify.py
node --check web/app.js
.venv/bin/python -m http.server 8080 --directory dist
```

打开 <http://localhost:8080/>，结束预览按 Ctrl+C。`dist/` 为完整静态站，可整体复制到静态主机。通过 HTTP 服务访问可正常加载数据文件。

## 保存可接续的工作

| 路径 | 接续用途 |
|---|---|
| `originals/`、`research/` | 原始资料、来源、缺口与切分依据 |
| `catalog/`、`catalog/pages/` | 题答关系、定位缓存、来源指纹 |
| `derived/` | 构建直接使用的 WebP 切片 |
| `catalog/teaching/blind/` | 答案阅读前冻结的独立推导 |
| `catalog/teaching/review/`、`followup/` | 初次及后续参考对照 |
| `catalog/teaching/guide/` | 合入订正后的学生讲义 |
| `notes/`、`CONTRIBUTING.md` | 教学规范、审查依据、维护步骤 |
| `scripts/`、`.github/workflows/` | 构建、检查与发布工具 |

换设备前把完成内容写入相应源文件，检查 `git diff` 后提交、推送，并记录分支名和提交号。新设备取回相同提交后运行进度及校验命令。`.venv/`、`dist/`、`output/`、`sites/` 被 Git 忽略；其中的报告、题包和构建产物可重建，尚未迁入源文件的草稿须另外移交并标明状态。

学生讲义按 [教学规范](TEACHING_STYLE_GUIDE.md) 修改 `guide` 层。历史记录与原件、切片通过哈希关联，冻结文件保留原内容；新得参考按 [维护说明](../CONTRIBUTING.md) 追加复核。题包可从已提交原件重新导出。

## 发布到 GitHub Pages

`.github/workflows/pages.yml` 在推送 `main` 时安装依赖、检查讲义、构建、校验并上传 `dist/`，通过 OIDC 部署。仓库 Pages 来源设为 **GitHub Actions**，生产环境为 `github-pages`，允许 `main` 发布。

1. 在工作分支完成构建和校验，提交推送，创建或更新 PR。
2. 审查通过后合并到 `main`，触发生产工作流。
3. 在 Actions 查找 **Build and deploy Chemistry Atlas**，确认运行成功且提交号正确。
4. 核对线上版本及文件，再检查代表性题答和原卷能否打开。

查询命令可在安装 GitHub CLI 且已登录的客户端运行：

```text
gh run list --repo Owen-Liuyuxuan/chemistry_competitions --workflow pages.yml --limit 5
gh api repos/Owen-Liuyuxuan/chemistry_competitions/pages
```

### 核对线上版本

在**干净的生产提交**构建后运行 `scripts/check_deployment.py`。可在独立检出目录完成，保留正在编辑的工作目录。

Windows PowerShell：

```powershell
.\.venv\Scripts\python.exe scripts/check_deployment.py
```

Linux/macOS Bash：

```bash
.venv/bin/python scripts/check_deployment.py
```

脚本要求本地 `dist/data/build.json` 标记工作区干净，并比较线上与本地六个核心文件的 SHA-256、题答切片哈希和原 PDF 响应，同时检查讲义覆盖。参数 `--base-url` 指定另一静态站地址，`--revision` 指定预期完整提交号，`--dist` 指定本地构建目录。

| 现象 | 检查与处理 |
|---|---|
| 提示从干净提交构建 | 提交或另存修改，在干净检出目录重新构建 |
| 线上核心文件与本地不同 | 比较 `data/build.json` 与 Actions 提交；部署刚结束时可等待缓存更新后重试 |
| 讲义覆盖或格式检查失败 | 查看 `output/guide-audit.json` 的题号，修复对应源文件后重建 |
| 题图或 PDF 无法打开 | 检查静态资源路径、部署是否完整及归档校验结果 |

需重新部署时，可对 `main` 手动运行 Pages 工作流。回退使用 `git revert` 生成可审查的反向提交，再推送 `main` 触发重建。

## 更新 ChatGPT Sites

现有项目 ID 为 `appgprj_6afac980b5408191a45b3f1421d05103`。使用 Sites 工具取得该项目的**已有 checkout 目录**，读取项目身份、当前版本及访问范围，再更新同一项目。

1. 先把目标提交发布到 GitHub Pages，按上节核对成功。在该提交的干净工作区构建 `dist/`，执行 `git fetch origin` 更新资源比对依据。
2. 将本地构建同步到已有 Sites checkout。脚本会核对两边的 `.openai/hosting.json`，复制页面、讲义及 `data/build.json`，并重写资源目录。
3. 使用 Sites 工具保存新版本并部署。源码同步、保存版本与上线是三个连续步骤。
4. 分别读取两站的 `data/build.json`，确认 `source_revision` 与目标提交一致；再检查 Sites 的题答、原卷入口和访问范围。

Windows PowerShell，在仓库根目录执行；提示出现时输入 Sites 工具返回的现有 checkout 绝对路径：

```powershell
$siteCheckout = Read-Host '已有 Sites checkout 的绝对路径'
.\.venv\Scripts\python.exe scripts/sync_site_mirror.py "$siteCheckout"
```

Linux/macOS Bash，在仓库根目录执行：

```bash
read -r -p '已有 Sites checkout 的绝对路径: ' site_checkout
.venv/bin/python scripts/sync_site_mirror.py "$site_checkout"
```

`sync_site_mirror.py` 接收已有目录作为唯一位置参数。与 `origin/main` 归档指纹相同的图像和原卷链接到 GitHub Pages，其他资源复制到 Sites；因此 Sites 是轻量镜像，公共资源的读取依赖 Pages。Sites 的目录会因资源 URL 改写而与 Pages 不同，版本核对采用提交标识与实际资源访问；上节的核心文件逐字节比较用于 GitHub Pages 或保持原构建文件的静态副本。

部署时沿用读取到的 Sites 访问范围；需要调整时明确设置目标权限，并重新读取确认。GitHub Pages 是公开站点，Sites 的访问设置分别维护。凭证保存在会话或工具配置中，项目源码保持可提交、可重建。
