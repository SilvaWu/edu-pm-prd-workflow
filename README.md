# edu-pm-prd-workflow

一套面向产品经理（PM）的 AI 工作流 skill 的**可分发安装盘**：`git clone` 之后一条命令装进任意项目，得到 **工作流 v3.2（服务运行时 3.3.0）** 的完整能力——从需求挖掘一路做到 **PRD → 原型 → 流程图 → 交互流程图 → 验收清单 → 数据分析**，并附带本机「原型导出 / 截图 / 编辑写回 / 飞书同步」服务。

所有交付物都是**自包含 HTML**（PRD、原型、流程图、验收清单、分析报告），可直接在浏览器打开、截图、粘贴或同步到飞书文档。

---

## 一键安装

```bash
# 1. 克隆安装盘（任选位置）
git clone https://github.com/SilvaWu/edu-pm-prd-workflow.git

# 2. 进入你的项目目录，执行安装
cd /path/to/your-project
bash /path/to/edu-pm-prd-workflow/scripts/init.sh
```

Windows 在项目目录执行（或在资源管理器里双击，会装到当前目录）：

```bat
C:\path\to\edu-pm-prd-workflow\scripts\init.bat
```

任意平台也可以直接调安装器：

```bash
python3 /path/to/edu-pm-prd-workflow/scripts/initialize.py --project .   # Windows: py -3
```

安装器是跨平台唯一入口，`init.sh` / `init.bat` 只是帮你找 Python 的薄壳。重复执行是安全的：运行时代码每次刷新到最新（旧版备份在 `.handoff/skill-backups/`），你改过的 workflow 会保留，新版写到 `.pm-workflow/updates/` 供对照合并。

装完后，把 `.agents/workflows/` 下的 Markdown 交给你的 AI 编码助手（作为 workflow / 规则加载）即可开始用。

---

## 虚拟环境用法

安装器与服务脚本都可以在 venv / conda 里运行，要求 Python ≥ 3.9。下列命令在克隆下来的仓库根目录开始执行。

```bash
python3 -m venv .venv
source .venv/bin/activate                # Windows: .venv\Scripts\activate
python scripts/initialize.py --project /path/to/your-project
cd /path/to/your-project
python scripts/start_service.py --check  # 首次自检
```

不激活虚拟环境时，把 `python` 换成 venv 里的解释器即可，例如 `.venv/bin/python scripts/initialize.py --project /path/to/your-project`（Windows 为 `.venv\Scripts\python.exe`）。

**依赖范围**：仓库里的 9 个 Python 文件（`scripts/initialize.py` 与 `assets/scripts/` 下的 8 个）中，只有 `prototype_server.py` 用到 playwright，且是在函数内懒加载；其余文件只依赖标准库。仓库不需要 `requirements.txt`：脚本会自建共享 venv（macOS 为 `~/Library/Application Support/pm-workflow/venv`），固定安装 `playwright==1.60.0`，并用该共享 venv 的解释器启动服务进程。

**三点须知**

- 自己的 venv 隔离对服务进程不生效：共享 venv 路径由 `Path.home()` 推导并写死，没有环境变量可改；共享 venv 自身包含运行所需依赖，不需要额外装包。
- macOS 常驻启动器如果在 venv 内被调用，会故意改用系统 `python3`：避免 venv 被重建后 launchd 里的路径失效。它只运行标准库代码，不影响导出。
- 脚本 shebang 是 `#!/usr/bin/env python3`，只有直接执行脚本（如 `./scripts/start_service.py`）时才由系统环境选择解释器；用 `python scripts/...` 时用的就是当前 shell 里的解释器。

---

## 装出来是什么

安装到目标项目根目录的文件（仅创建共享目录，产物目录写需求时按需创建）：

```text
.agents/
  workflows/
    edu-pm-prd.md               主工作流：需求采集 → PRD → 原型 → 流程图 → 交付评审 → 上下文交接
    edu-pm-demand.md            需求挖掘：竞品/用户反馈 → 聚类与情绪分析 → 需求洞察报告
    edu-pm-acceptance.md        验收清单：基于 PRD 生成可交互自测清单
    edu-pm-data-analysis.md     数据分析：上线数据 → 漏斗诊断 / 归因 → 分析看板
  设计规范.md                   原型与视觉稿基础规范（飞书 Universe Design 色板、字体、待补项）
scripts/
  pm_runtime.py                 项目标识与端口推导、配置读写、健康检查
  pm_bootstrap.py               解释器探测、运行环境准备、浏览器引擎探测、子进程拉起
  start_service.py              导出服务唯一命令行入口（--serve/--doctor/--check/--install/--background）
  prototype_server.py           HTTP 预览与导出服务（截图/快照/写回/资产/飞书同步）
  prototype_launcher.py         按需启动器：收到请求才拉起服务，空闲自退
  pm_launchagent.py             macOS LaunchAgent 注册/同步
  install_launcher.sh           macOS 启动器安装/卸载壳
  prototype-export-client.js    原型/PRD 页面导出客户端（端口动态读取，不写死）
  prototype-edit-client.js      原型页页面级编辑（文字/卡片增删排序，保存写回 HTML）
  feishu_sync.py                飞书 OpenAPI 同步：Grid 并排图片 + 五列表格
  validate_prd.py               PRD 机械校验（交付前必跑）
  prd-content.html              PRD 正文骨架模板（复制后填入需求内容）
  pencil-draw-prompt.md         Pencil 绘图提示词模板
关键点.md                        历代版本的踩坑记录（改脚本前先读）
.mcp.json.example                MCP 配置示例（Pencil 绘图服务，按需复制为 .mcp.json）
启动原型导出服务.command          macOS 双击入口
启动原型导出服务.bat              Windows 双击入口（纯 ASCII，CRLF）
.gitignore / .gitattributes      运行时产物忽略规则与换行锁定
```

安装器自身还会生成：

- `.pm-workflow/installed.json`：版本号 + 每个已安装文件的 sha256 + 待更新清单（已写入 `.gitignore`，不入库）；
- `.pm-workflow/runtime.json` 与 `scripts/pm-runtime-config.js`：项目标识、服务端口、启动器端口与访问 token（已 gitignore）；
- `.handoff/`：会话交接、备份与飞书凭证目录（默认 gitignore）。

---

## 使用流程

以下按仓库 `.agents/workflows/` 里实际存在的四条流程说明。主链路是 PRD；需求挖掘、验收清单、数据分析是三条可独立调用的支线。

**共同约定**

- 每个需求只用一个顶层目录 `[需求名]/`，谁先开工谁创建；之后所有步骤复用同一个目录和同一个需求名。
- 子目录只建当前步骤实际用到的：`需求文档/ 原型/ 流程图/ 原型截图/ 需求挖掘/ 验收清单/ 数据分析/`；另有一个 `沟通记录.md` 随需求存放。
- 把对应 workflow 文件交给 AI 编码助手加载后开始，例如主链路加载 `.agents/workflows/edu-pm-prd.md`。
- 产物都是自包含 HTML，浏览器直接打开；需要导出截图、编辑写回或复制全文时，先按下文「本地服务」一节让服务处于运行状态。

### 主链路：需求 → PRD → 原型 → 流程图 → 交付评审

对应 `.agents/workflows/edu-pm-prd.md`，按以下步骤执行。

1. **需求采集与确认**：用户用任意形式描述需求（一句话、截图、语音转文字均可）。按 6 个关键维度评估信息完整度：不足时追问 3–5 个问题，充足时结构化复述并反向确认；撰写前先告知本次 PRD 保留/省略哪些章节，确认后再写。确认结论写入 `[需求名]/沟通记录.md`。
2. **产出 PRD**：复制 `scripts/prd-content.html` 作为正文骨架，按固定章节顺序填写；核心骨架（项目信息、版本记录、需求背景、需求目标、详细方案）始终保留，其余章节按需求裁剪；详细方案一行对应一个界面或一个状态变体。
   - 产出：`[需求名]/需求文档/[需求名]-PRD.html`
3. **产出原型**：单文件 HTML，用 URL hash 切换页面状态，无 hash 时平铺全部页面；原型文案、数据、状态必须与 PRD 对应功能节一致；引入 `scripts/prototype-export-client.js` 提供导出，引入 `scripts/prototype-edit-client.js` 支持页面级编辑写回。
   - 产出：`[需求名]/原型/[需求名]-prototype.html`
   - 可选：`[需求名]/原型截图/*.png`（通过导出服务生成，供 PRD 的「界面原型」列引用）；`[需求名]/原型/[需求名].pen`（Pencil 高保真模式）
4. **产出流程图与交互流程图（按需）**：业务流程图用 Mermaid 独立 HTML；交互流程图把所有核心界面拼成一张带直角跳转箭头的画布；时序图是 PRD 内的 Mermaid 源码文本章节，不单独落文件。
   - `[需求名]/流程图/[需求名]-flow.html`：整体业务流程图
   - `[需求名]/流程图/[需求名]-flow-<模块序号>.<功能序号>.html`：各功能节【流程说明】用图
   - `[需求名]/流程图/[需求名]-screenflow.html`：交互流程图
5. **交付与评审**：先跑 `python3 scripts/validate_prd.py [需求名]/需求文档/[需求名]-PRD.html` 做机械校验，再按 workflow §5.2 的检查清单人工核对；飞书交付点「同步到飞书」，钉钉/Word 用「一键复制全文」。评审意见迭代时同步更新 PRD、原型与流程图，并补 PRD 版本记录；最终归档在 `[需求名]/需求文档/`。
6. **上下文交接（按需）**：上下文将满或需要换会话时，先把未记录的沟通补进 `[需求名]/沟通记录.md`，再写 `.handoff/[需求名]-handoff.md`（进度、决策、已产出文件、待确认项、下一步），末尾附新窗口恢复指令。

### 支线流程

**需求挖掘** — `.agents/workflows/edu-pm-demand.md`

- 时机：产品规划、功能立项或新需求调研前，常是某个需求最先跑的一步，可独立创建 `[需求名]/`。
- 做什么：确认关注的产品功能、竞品与数据渠道；收集用户原声（用户提供导出数据；环境受限时以模拟反馈作为分析基础）；做痛点聚类、情绪打分、词频统计；横向对比竞品并推导机会点。
- 产出：`[需求名]/需求挖掘/[需求名]-需求洞察.html`
- 衔接：洞察结论可作为主链路 PRD「需求背景」的证据与选题依据。

**验收清单** — `.agents/workflows/edu-pm-acceptance.md`

- 时机：研发提测后、上线前的功能验收。
- 做什么：读取同一需求的 PRD，拆出核心流程、边界与异常、UI 还原度、数据埋点四类验收项；生成可点击切换「通过 / 未通过 / 跳过」的清单，支持进度统计、筛选、模块折叠，并用 `localStorage` 保存进度。
- 产出：`[需求名]/验收清单/[需求名]-验收清单.html`
- 衔接：输入是主链路已产出的 PRD，必须使用完全相同的 `[需求名]`。

**数据分析** — `.agents/workflows/edu-pm-data-analysis.md`

- 时机：功能上线后的首周/首月复盘、A/B 测试或日常指标分析。
- 做什么：接收 CSV/Excel 文本、BI 看板截图或口述指标；计算 KPI、梳理转化漏斗、做异常归因；输出 3–5 条带优先级的行动项。
- 产出：`[需求名]/数据分析/[需求名]-数据分析.html`
- 衔接：可承接已上线需求做复盘，也可作为独立分析专题开局；行动项可作为下一轮 PRD 的需求输入。

### 流程衔接

四条流程共用同一个 `[需求名]/`，顺序不固定，PRD 不是必须先跑的一步：

```text
需求挖掘 ──洞察/证据──▶ PRD + 原型 + 流程图 ──PRD──▶ 验收清单
                                │
                                └──上线数据──▶ 数据分析 ──行动项──▶ 下一轮 PRD
```

---

## 这套工作流能做什么

### 四条工作流

| 文件 | 作用 | 产物 |
|---|---|---|
| `edu-pm-prd.md` | 主链路。对话式需求采集（6 维度评估 + 追问/反向确认）→ PRD → 原型 → 流程图/交互流程图/时序图 → 交付评审 → 上下文交接 | `[需求名]/需求文档/`、`[需求名]/原型/`、`[需求名]/流程图/` |
| `edu-pm-demand.md` | 需求挖掘：整理用户反馈/竞品评价，做痛点聚类、情绪打分、词频统计，推导机会点 | `[需求名]/需求挖掘/[需求名]-需求洞察.html` |
| `edu-pm-acceptance.md` | 读 PRD 拆出验收维度（核心流程 / 边界异常 / UI 还原 / 埋点），生成带进度统计和 localStorage 保存的自测清单 | `[需求名]/验收清单/[需求名]-验收清单.html` |
| `edu-pm-data-analysis.md` | 上线数据复盘：KPI 概览、转化漏斗、异常归因、行动项 | `[需求名]/数据分析/[需求名]-数据分析.html` |

产物按「需求名」收进同一个顶层文件夹 `[需求名]/`，谁先开工谁建，其余步骤复用；子目录用到才建，不预建空目录。`scripts/`、启动入口、`.agents/` 等共享资源始终留在项目根目录。

### v3.2 的关键能力

- **PRD 结构固定、可裁剪**：章节顺序固定，核心骨架（项目信息 / 版本记录 / 需求背景 / 需求目标 / 详细方案）恒保留，其余 7 章按需省略；不设独立「异常与边界」章，边界进对应功能的【边界说明】。
- **先复制骨架，再跑校验**：`scripts/prd-content.html` 提供正确类名、固定表头、`colgroup`、`.desc-block` 结构与 `data-preview` 占位；交付前跑 `scripts/validate_prd.py` 做机械校验。
- **全文档可编辑 + 撤销重做 + 一键复制**：正文 `contenteditable`、全表增删行、列宽/行高拖拽，⌘Z / Ctrl+Z 撤销、⌘⇧Z / Ctrl+Y 重做；「一键复制全文」把原型 iframe 转成内联 base64 图片（2000px / 质量 0.9）。
- **右侧双栏原型预览**：默认收起，点「双栏预览」才展开，带缩放与 scroll-spy 联动。
- **交互流程图**：所有核心界面拼成一张画布，直角（Manhattan）折线箭头，内置 `auditFlow()` 零遮挡审计，未通过则拦截导出。
- **时序图**：可复制的 Mermaid 源码文本块（`sequenceDiagram` + `stateDiagram-v2`）。
- **飞书并排交付（v3.2 新增）**：PRD 的「同步到飞书」走 `/api/feishu-sync`，由 `feishu_sync.py` 通过 OpenAPI 建 Docx，图片与五列表格并排成 `Grid`，不再依赖剪贴板粘贴。
- **流程图统一浅色主题**：`theme:'base'` + 固定 `themeVariables` + `curve:'linear'`，与 PRD、交互流程图共用主色。

### 本地服务

```bash
python3 scripts/start_service.py --serve          # 前台启动
python3 scripts/start_service.py --background     # 后台启动
python3 scripts/start_service.py --doctor         # 环境体检（排查问题先跑这个）
python3 scripts/start_service.py --check          # 只检查依赖
```

macOS 安装时会默认注册按需启动器（launchd socket 激活）：首次点导出/一键复制全文时由 launchd 拉起服务，启动器处理完请求后空闲 120 秒自退；服务本体启动后会保持运行，后续导出直接复用。不想用可以：

```bash
bash scripts/install_launcher.sh --uninstall
```

Windows 双击 `启动原型导出服务.bat` 并保持窗口开着即可快速验证。

---

## 校验 PRD

```bash
python3 scripts/validate_prd.py [需求名]/需求文档/[需求名]-PRD.html
# 不带参数时先扫描 [需求名]/需求文档/*-PRD.html；没有则扫描根目录 *-PRD.html
```

只覆盖可机械判定的结构问题（章节独立性、固定表头列数、埋点命名、详细方案 `h3/h4 + section.fn`、四必出块、页面元素五列表、无像素尺寸、章节编号连续性等）；遮挡、字号、配色等视觉问题仍需人工按 `.agents/workflows/edu-pm-prd.md` 的 §4.3 / §4.6 核对。

退出码：`0` 全通过 / `1` 有未通过 / `2` 没找到文件。

---

## 飞书同步（可选）

`/api/feishu-sync` 由 PRD 页面调用，凭证存放在项目根目录 `.handoff/feishu-credentials.json`（仅 `app_id` / `app_secret`，权限 0600），也可以用环境变量 `PM_FEISHU_CREDENTIALS` 指向同格式文件。`.handoff/` 属于运行时数据，不在本仓库中，需要使用时自行创建。生成的文档默认租户内可见；本机 `localhost` 链接只在服务运行时对当前机器有效。

---

## 版本说明

- 当前工作流版本 **v3.2**，服务运行时版本 **3.3.0**（`关键点.md` 首行标注运行时基线）。
- 本版本提供：PRD 骨架与机械校验、业务流程图 / 交互流程图 / 时序图、全文档编辑与撤销重做、双栏原型预览、飞书并排交付（`feishu_sync.py` + `/api/feishu-sync`）、`prototype-edit-client.js` 编辑写回、`设计规范.md` 设计基线。
- 本仓库是**安装盘**，不含任何具体需求的 PRD、原型、流程图、截图或分享包产物。

## 仓库结构

```text
SKILL.md                    技能说明与安装指引（给 AI 助手读的入口）
README.md                   本文件
scripts/
  initialize.py             跨平台安装器（唯一逻辑入口）
  init.sh / init.bat        macOS/Linux 与 Windows 薄壳
  known_hashes.json         历代已发布资产的内容哈希
assets/
  workflows/                四条工作流说明书（安装到 .agents/workflows/）
  scripts/                  运行时脚本（安装到项目根 scripts/）
  templates/                PRD 骨架、Pencil 提示词、关键点、设计规范
  config/mcp.json.example   MCP 配置示例
```

## 运行时产物与忽略规则

`.pm-workflow/`、`.handoff/`、`scripts/pm-runtime-config.js`、`scripts/.venv/` 都是本机运行时数据（含项目 token 或机器相关信息），已被安装器写入 `.gitignore`，不应提交。具体需求的产物统一放在 `[需求名]/` 下。
