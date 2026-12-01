# edu-pm-prd-workflow

一套面向产品经理（PM）的 AI 工作流 skill：用 Markdown 说明书驱动 AI 编码助手，从需求挖掘一路做到 **PRD → 原型 → 流程图 → 验收清单 → 数据分析**，并附带一个本机「原型导出 / 截图 / 写回 / 飞书同步」服务。

所有交付物都是**自包含 HTML**（PRD、原型、流程图、验收清单、分析报告），可直接在浏览器打开、截图、粘贴到飞书文档。

---

## 目录结构

```
.agents/
  workflows/
    edu-pm-prd.md               主工作流：需求采集 → PRD → 原型 → 流程图 → 交付评审 → 上下文交接
    edu-pm-demand.md            需求挖掘：竞品/用户反馈 → 聚类与情绪分析 → 需求洞察报告
    edu-pm-acceptance.md        验收清单：基于 PRD 生成可交互自测清单
    edu-pm-data-analysis.md     数据分析：上线数据 → 漏斗诊断 / 归因 → 分析看板
  设计规范.md                   原型与视觉稿的基础规范（飞书 Universe Design 的色板、字体、待补项）
scripts/                        运行时代码（导出服务、环境自检、校验、飞书同步）
关键点.md                       历代版本的踩坑记录（"问题 → 思路"），改脚本前建议先读
启动原型导出服务.command         macOS 双击入口
启动原型导出服务.bat             Windows 双击入口（纯 ASCII，CRLF）
.pm-workflow/installed.json     安装元数据：版本号 + 每个已安装文件的 sha256
.mcp.json.example               MCP 配置示例（Pencil 绘图服务）
.gitattributes / .gitignore     换行与忽略规则
```

### 四条工作流（`.agents/workflows/`）

| 文件 | 作用 | 产物 |
|---|---|---|
| `edu-pm-prd.md` | 主链路。对话式需求采集（6 个维度评估 + 追问/反向确认）→ 产出 PRD → 原型 → 流程图/时序图 → 交付评审 → 上下文交接 | `[需求名]/需求文档/`、`[需求名]/原型/`、`[需求名]/流程图/` |
| `edu-pm-demand.md` | 需求挖掘：整理用户反馈/竞品评价，做痛点聚类、情绪打分、词频统计，推导机会点 | `[需求名]/需求挖掘/[需求名]-需求洞察.html` |
| `edu-pm-acceptance.md` | 读 PRD 拆出验收维度（核心流程 / 边界异常 / UI 还原 / 埋点），生成带进度统计和 localStorage 保存的自测清单 | `[需求名]/验收清单/[需求名]-验收清单.html` |
| `edu-pm-data-analysis.md` | 上线数据复盘：KPI 概览、转化漏斗、异常归因、行动项 | `[需求名]/数据分析/[需求名]-数据分析.html` |

四条流程共用一条目录约定（写在每个 workflow 开头）：**产物按「需求名」收进同一个顶层文件夹 `[需求名]/`**，谁先开工谁建这个目录，其余步骤复用；子目录（`需求文档/ 原型/ 流程图/ 原型截图/ 需求挖掘/ 验收清单/ 数据分析/`）用到才建，不预建空目录。`scripts/`、启动入口、`.agents/` 等共享资源始终留在项目根目录。

`设计规范.md` 是四条流程产出的原型/视觉稿的基础规范：品牌色 `#1456F0`、UD 蓝色阶梯、文字灰阶、字重约定，并明确标注了尚未抄录完整的字号行高表等待补项；具体产品需要偏离时，在文末「产品级覆盖」登记。

### `scripts/` 各脚本作用

| 脚本 | 作用 |
|---|---|
| `start_service.py` | 导出服务的唯一命令行入口，负责参数解析并调度 `pm_bootstrap`。支持 `--serve`（占用当前窗口启动，双击入口走的就是这条）、`--doctor`（打印环境体检）、`--check`（只检查依赖）、`--install`（强制重装共享运行环境）、`--background`、`--open-browser`、`--read-only`、`--host`、`--no-download` |
| `pm_bootstrap.py` | 「确保服务可用」的唯一代码路径：准备共享 venv 与浏览器引擎、前台/后台拉起服务、`doctor` 环境自检。`.command`、`.bat` 与启动器都调它 |
| `pm_runtime.py` | 项目级配置：按 `project_id` 确定性地把端口推导到 20000–32767，冲突时换 salt 自愈并回写；`ensure_config()` 缺配置即创建（配置目录被 gitignore，clone 后不应报错） |
| `prototype_server.py` | HTTP 预览与导出服务。提供 `/api/screenshot`（导出 PNG）、`/api/snapshot`（单页 base64 PNG，供 PRD「一键复制全文」替换 iframe）、`/api/save-html`（浏览器内编辑后写回本地文件）、`/api/asset`、`/api/revision`、`/api/feishu-sync`、`/api/health`、`/api/status`；截图走 Playwright/Chromium 的真实渲染 |
| `prototype_launcher.py` | 按需启动器：浏览器请求到来时把服务拉起来，空闲后自退。macOS 走 socket 激活（由 launchd 持有端口，项目空闲时没有常驻进程） |
| `pm_launchagent.py` | 注册/同步 macOS LaunchAgent（`com.pm-workflow.launcher.<project_id>`，每个项目独立），端口变化后同步 plist |
| `install_launcher.sh` | `pm_launchagent` 的 shell 壳：`bash scripts/install_launcher.sh` 注册，`--uninstall` 卸载。仅 macOS |
| `validate_prd.py` | PRD 机械校验：章节独立性、固定表头列数、埋点命名、详细方案 `h3/h4 + section.fn` 结构、四个必出块、页面元素五列表、无像素尺寸、章节编号连续性等。`python3 scripts/validate_prd.py [文件...]`，不带参数则递归查找 `*-PRD.html`；退出码 0 全通过 / 1 有未通过 / 2 没找到文件 |
| `feishu_sync.py` | 把 PRD 页面提交的结构化内容通过飞书 OpenAPI 建成 Docx 块（图片先建块再 `upload_all` + `replace_image`，表格用 Grid 并排布局）。由服务的 `/api/feishu-sync` 调用 |
| `prototype-export-client.js` | 原型/PRD 页面里的导出客户端，动态读取 `pm-runtime-config.js` 下发的端口，不写死 |
| `prototype-edit-client.js` | 原型页的页面级编辑：文字/卡片增删排序，保存时下载更新后的 HTML，改动清单内嵌为 `pm-proto-changes` |
| `prd-content.html` | PRD 正文骨架模板（v2.11），复制后填入需求内容 |
| `pencil-draw-prompt.md` | 交给 Pencil 绘图助手的提示词模板（页面名称、文案、数据须以已确认的 PRD / 原型为准） |

### 其他

- **`关键点.md`**：按版本记录设计取舍与踩坑（端口自愈、Windows 批处理编码、launchd 自杀竞态、飞书块结构等）。改动运行时脚本前先读对应版本，能避免重复踩坑。
- **`.pm-workflow/installed.json`**：安装/更新元数据，含 `version`（当前 3.3.0）、`files`（每个文件的 sha256）和 `pending_updates`，用于判断文件是否被本地改动、是否需要写入待更新目录。
- **`.mcp.json.example`**：可选的 MCP 配置示例（Pencil 绘图服务），需要时复制为 `.mcp.json` 并按本机路径调整。
- **`.gitattributes`**：`*.command`、`*.sh` 锁 LF，`*.bat` 锁 CRLF，其余 `text=auto`。

---

## 本地启动

### 环境要求

- Python **3.9+**（`start_service.py` 会显式检查版本）
- 首次启动会自动准备共享运行环境（venv + 截图引擎），优先复用系统已装的 Chrome/Edge，没有才下载 Chromium；`--no-download` 可禁止下载

### 方式一：双击启动（推荐）

1. macOS 双击 `启动原型导出服务.command`；Windows 双击 `启动原型导出服务.bat`
2. **保持这个终端窗口开着**
3. 打开任意 `[需求名]/原型/*.html` 或 `[需求名]/流程图/*.html`，点页面上的导出按钮即可存 PNG

两个入口只负责切到项目目录、探测可用的 Python、出错时留住窗口；实际逻辑都在 `scripts/start_service.py --serve`。

### 方式二：命令行

```bash
python3 scripts/start_service.py --serve          # 前台启动
python3 scripts/start_service.py --background     # 后台启动
python3 scripts/start_service.py --doctor         # 环境体检（排查问题先跑这个）
python3 scripts/start_service.py --check          # 只检查依赖，不启动
```

`--doctor` 会一次打印 Python 版本、运行环境状态、浏览器引擎、端口 bind 实测、配置文件是否存在、代理变量，适合远程排查时直接截图。

端口不需要手配：由项目 ID 确定性推导到 20000–32767，冲突会自动换端口并回写 `.pm-workflow/runtime.json`（每次端口变化时会重写 `scripts/pm-runtime-config.js` 供页面读取）。这两个文件是运行时产物，已被 `.gitignore` 忽略。

### 可选：macOS 按需自动启动

不想每次先双击脚本，可以注册 socket 激活的 LaunchAgent：

```bash
bash scripts/install_launcher.sh              # 安装 / 重新注册
bash scripts/install_launcher.sh --uninstall  # 卸载
```

它**不是常驻进程**：端口由 launchd 持有，空闲时项目下没有任何进程在跑，浏览器触发导出时才拉起服务、结束后自退。Windows 暂无此机制，直接保持 `.bat` 窗口开着即可。

### 校验 PRD

```bash
python3 scripts/validate_prd.py [需求名]/需求文档/[需求名]-PRD.html
# 不带参数时递归校验当前目录下所有 *-PRD.html
```

只覆盖可机械判定的结构问题；遮挡、字号、配色等视觉问题仍需人工按 `.agents/workflows/edu-pm-prd.md` 的 §4.3 / §4.6 核对。

### 飞书同步（可选）

`/api/feishu-sync` 由 PRD 页面调用，凭证存放在项目根目录 `.handoff/feishu-credentials.json`（权限 0600）。`.handoff/` 属于运行时数据，不在本仓库中，需要使用时自行创建。生成的文档默认租户内可见；本机 `localhost` 链接只在服务运行时对当前机器有效。

---

## 怎么用这套工作流

1. 把 `.agents/workflows/` 下的 Markdown 交给你的 AI 编码助手（例如作为 workflow/规则加载），它会按步骤执行并产出 HTML。
2. 主链路用 `edu-pm-prd.md`：给一段需求描述（一句话、截图、语音转文字都可以），它会先做 6 维信息完整度评估，缺信息就追问（控制在 3–5 个问题），信息足够就反向确认，再开始产出。
3. 需要调研、验收、复盘时，分别调用 `edu-pm-demand.md`、`edu-pm-acceptance.md`、`edu-pm-data-analysis.md`；同一需求务必使用**完全一致**的 `[需求名]`，产物才会归到同一个目录。
4. 产出原型后，按「本地启动」开着导出服务，即可在页面里导出 PNG、编辑写回、把 PRD 全文（含原型截图）一键复制到飞书。

> 运行时会生成 `.pm-workflow/`（配置、日志、待更新文件）、`.handoff/`（交接与凭证）、`[需求名]/`（各需求的产物）。除 `installed.json` 外，这些都不入库。
