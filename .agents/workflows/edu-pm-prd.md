---
description: PM需求产出工作流：输入需求描述，产出PRD+原型+流程图
---

# PM需求产出工作流

## 触发方式

当用户提供一个需求描述时，按以下步骤产出标准化交付物。

---

## 需求目录归属规则（所有步骤的前置约定 · 极度重要）

> **铁律：产物一律按「需求名」收纳到同一个顶层文件夹里，谁先开工谁负责建这个文件夹，后续步骤一律复用它，不再另起。**

1. **开工前先查同名目录**：任何一步（需求采集/PRD/原型/流程图，乃至需求挖掘、验收、数据分析）真正落盘前，先看项目根目录下是否已存在该需求的同名文件夹 `[需求名]/`。
   - **已存在** → 直接复用，把本步产出放进它对应的子目录（如 `[需求名]/需求文档/`、`[需求名]/原型/`）。
   - **不存在** → 以需求名新建顶层文件夹 `[需求名]/`，再在其下建本步需要的子目录。
2. **谁先做谁建家**：本工作流不假设一定先有 PRD。若用户先做的是需求挖掘或数据分析，则由那一步首次创建 `[需求名]/`；之后做 PRD/原型/流程图时复用同一个 `[需求名]/`，所有产物都收在这一个需求目录内，不重复另建。
3. **子目录用到才建**：一个需求目录下最多包含这 7 类子目录 —— `需求文档/ 原型/ 流程图/ 原型截图/ 需求挖掘/ 验收清单/ 数据分析/`，外加 `沟通记录.md`。**只创建当前步骤实际用到的子目录**，不预建空文件夹。
4. **共享资源不进需求目录**：`scripts/`、两个启动入口（`启动原型导出服务.command` / `.bat`）、`.handoff/`、`.pm-workflow/`、`关键点.md`、`.mcp.json`、`.agents/` 为所有需求共享，始终留在项目根目录。
5. **需求名一致性**：同一需求在所有工作流中使用**完全相同**的 `[需求名]`，确保各步产出归入同一文件夹；命名有歧义时先与用户确认。

---

## 步骤一：对话式需求采集与确认

采用「灵活对话式」而非固定模板：用户自由描述需求，AI主动评估、追问、确认。

### 1.1 接收需求

- 用户可以用**任意形式**输入需求：一句话、一段描述、截图、语音转文字均可
- 不要求用户填写固定模板，降低输入门槛

### 1.2 信息完整度评估

收到需求后，AI对照以下 **6个关键维度** 评估信息完整度：

| 维度 | 说明 | 重要程度 |
|------|------|----------|
| **问题/背景** | 为什么要做？现状数据是什么？ | ⭐⭐⭐ 必须 |
| **目标** | 做了之后要达成什么？量化指标？ | ⭐⭐⭐ 必须 |
| **用户与场景** | 谁在什么时间、地点和任务场景下使用？ | ⭐⭐⭐ 必须 |
| **现有方案** | 当前做法是什么？有何不足？ | ⭐⭐ 重要 |
| **业务规则** | 核心规则和限制条件 | ⭐⭐ 重要 |
| **材料** | 埋点字典、设计规范或主色、已有原型/截图、参考文档 | ⭐⭐ 重要 |
| **参考/方向** | 竞品参考、心中初步方案、设计稿草图 | ⭐ 加分 |

> **「材料」维度为什么单独列：** 埋点章节的字段名和枚举值必须沿用埋点字典（§2.2 ⑨），主色要么沿用品牌规范要么由用户指定（§2.5 ②），【界面原型】优先用已有高清截图（§2.3）。这些材料**在需求确认阶段就该问一次**——否则写到一半才发现缺字典，只能回头打断用户，或被迫编字段。
> 追问话术示例：「你手上有没有①埋点字典②设计规范/主色③现成的原型或界面截图？有的话发我，没有我就按规范里的默认值来，埋点先写待确认。」

### 1.3 智能追问或确认

根据评估结果，采取两种策略：

**信息不足时 → 追问**
- 只追问缺失的关键维度，不重复已有信息
- 追问控制在 **3-5个问题** 以内，避免信息轰炸
- 问题要具体，不要问"还有什么要补充的吗"这种开放式问题
- 示例：
  > 了解了你要优化移动端内容发布流程，再确认几点：
  > 1. 当前提交率大概多少？目标提升到多少？
  > 2. 支持哪些内容类型？（文字/图片/视频/文件）
  > 3. 有没有参考的竞品做法？

**信息充足时 → 反向确认**
- 将理解到的需求**结构化复述**给用户
- 明确列出：要做什么、不做什么、关键规则、成功指标
- 请用户确认无误后再开始撰写
- 示例：
  > 和你确认下我的理解：
  > - **目标**：内容发布完成率 60% → 80%
  > - **范围**：移动端创作者，内容发布场景
  > - **核心改动**：优化发布入口+增加草稿提醒机制
  > - **不做**：不改内容审核流程
  > - **产出**：PRD + 原型
  > 以上理解正确吗？确认后我开始写。

### 1.3.1 章节裁剪预告（撰写 PRD 前必做）

> PRD 章节按需求大小裁剪（见 2.2）。在反向确认的同时，AI 必须**根据需求复杂度预判本次 PRD 拟保留/省略哪些章节，并先告知用户**，确认后再写。**不得默默省略。**

- 评估方式：核心骨架（项目信息、版本记录、需求背景、需求目标、详细方案）始终保留；其余 7 个可选章节（需求概述/业务流程图/交互流程图/数据埋点/时序图/上线计划/附录）按 2.2 的判断依据逐一评估留还是省。
- **不要为"章节完整"而新增独立的异常/边界章节**——边界情况一律写进详细方案对应功能节的【边界说明】（见 §2.3.1），文档级不再设该章。
- 简单需求直接选定需要的章节并简要告知即可；只对确有歧义、影响方案取舍的地方提问。用户已明确要求保留或删除的章节照办，不再重复确认。
- 在确认消息里附一行「本次章节」说明，例如：
  > 这个需求比较小（仅调整一处文案，无新流程/无新埋点），我打算这样组织 PRD：
  > - **保留**：项目信息、版本记录、需求背景、需求目标、详细方案
  > - **省略**：业务流程图（无多步骤流程）、数据埋点（无新事件）、上线计划（直接全量）
  > 你看这样可以吗？或者有哪章你希望保留？
- 用户若要求保留某章，则照办；用户认可后再进入撰写。
- **产出物联动**：若省略「业务流程图」章节，则**不产出**整体业务流程图 `[需求名]/流程图/[需求名]-flow.html`（步骤四 4.1–4.5 跳过）；但详细方案各功能节的【流程说明】仍必须产出流程图 `[需求名]-flow-<编号>.html`（图绑定功能节，不随该章节裁剪）。若省略「交互流程图」章节，则**不产出** `[需求名]/流程图/[需求名]-screenflow.html`（§4.6 跳过）；三者都省略且无功能节时则不产出 `[需求名]/流程图/` 目录。「时序图」是 PRD 内的文本章节（Mermaid 源码块，见 §4.7），不产出独立文件，省略则整章不写。其余可选章节的省略只影响 PRD 内对应章节，不影响原型产出。

### 1.4 确认后进入下一步

- 用户确认「没问题」+ 认可章节组织后，进入PRD撰写阶段
- 本次确认的结论（目标 / 范围 / 不做 / 核心改动 / 成功指标 / 章节取舍）随手落进 `[需求名]/沟通记录.md`，供后续会话与迭代复核（见 §6.2）。

> **确认内容 → PRD 落点映射（照这张表搬运，别让确认过的东西掉在地上）：**

| 1.3 确认时说的 | 写进 PRD 哪里 |
|---|---|
| 要做什么 / 核心改动 | 「三、需求概述」功能清单表 + 「六、详细方案」各功能小节 |
| 成功指标 / 量化目标 | 「二、需求目标」的 5 列表（无基线写「待基线确认」） |
| **不做** / 范围之外 | 「三、需求概述」的**范围块**（本期范围 / 暂不展开）——见 §2.2 ⑤ |
| 背景、现状数据、证据 | 「一、需求背景」三段式（谁·什么场景·什么问题 → 影响 → 证据/来源） |
| 关键业务规则、限制条件 | 跨页共享的 → 「三、需求概述」规则表；单页的 → 该功能小节【功能逻辑】 |
| 埋点字典、字段参考 | 「七、数据埋点」；没给就写「待确认」并进结尾待确认清单 |
| 尚不确定 / 待补 / 待某人拍板 | 正文末尾「待后续确认的产品口径」清单——见 §2.2 ⑧ |
| 章节保留 / 省略清单 | 直接决定 PRD 实际章节（1.3.1），并在交付说明里复述 |

---

## 步骤二：产出PRD（HTML格式）

### 2.1 格式规范

> **重要：** 输出格式必须是 **HTML文件**，而非Markdown。原因：Markdown粘贴至钉钉文档时会丢失表格格式，HTML经浏览器渲染后截图或复制保留格式效果最佳。

1. 将PRD保存为 `[需求名]/需求文档/[需求名]-PRD.html`（相对于项目根目录）
   > **目录归属：** 遵循文档顶部「需求目录归属规则」——先查 `[需求名]/` 是否已存在（可能由先行的需求挖掘/数据分析创建），有则复用、没有则新建，PRD 放进其 `需求文档/` 子目录。
2. HTML中内嵌所有CSS，无需外部依赖，确保脱机可用

### 2.2 PRD结构（固定顺序，按需求裁剪）

> **先复制骨架，再填内容（极度重要）。** 以 `scripts/prd-content.html`（安装 skill 时从 `assets/templates/` 装进项目；未安装时直接用 skill 目录里那份）为起点——里面已写好正确的类名、各表表头、`colgroup` 列宽、`.desc-block` 结构、`section.fn` 骨架与 `data-preview` 占位。**不要从零手写 HTML**：历史 PRD 的翻车（功能节用 `<br>` 硬换行、表头列数写错、漏 `colgroup`）几乎全部源于凭记忆重建结构。**写完必须跑一次 `scripts/validate_prd.py`（见 §5.2），红了先修再交付。**

**参考结构（自上而下的固定相对顺序）：**

```
文档标题（h1.doc-title） → 副标题（p.doc-sub：目标用户 · 涉及端 · 版本号）
📋 项目信息 → 📝 版本记录
一、需求背景 → 二、需求目标 → 三、需求概述（功能清单）
四、业务流程图 → 五、交互流程图 → 六、详细方案 → 七、数据埋点 → 八、时序图
（上线计划、附录：确有需要时才补，排在最后）
```

**① 核心骨架（任何需求都必出，不可省）：**

| 章节 | 说明 |
|------|------|
| 📋 项目信息 | 项目名/版本号/负责人等文档元信息，**独立成表** |
| 📝 版本记录 | 变更历史表，**独立成表** |
| 一、需求背景 | 为什么要做（写法见下方「⑥ 需求背景」） |
| 二、需求目标 | 要达成什么（写法见下方「④ 需求目标」） |
| 六、详细方案（按一级模块/二级功能分节：需求描述 / 流程说明 / 界面原型 / 页面元素） | PRD 核心，绝不省 |

> **不要把「项目信息」和「版本记录」合并成一张表**——它们是两个独立模块，字段语义不同。

**② 按需裁剪（AI 根据需求判断是否需要，可整章省略）：**

| 章节 | 建议省略的判断依据 |
|------|----------|
| 三、需求概述（功能清单表格） | 功能点极少（如仅 1-2 个）时可省，直接进详细方案 |
| 四、业务流程图（PRD 内嵌渲染好的图，iframe；禁止只写文字步骤） | 无多步骤流程、无分支/状态流转的小需求 → 省 |
| 五、交互流程图（全部核心界面拼成一整张带箭头跳转链路图，嵌入 iframe，见 §4.6） | 核心界面 ≤2 个、或页面间无跳转链路且无状态流转 → 省 |
| 七、数据埋点 | 不涉及新增埋点事件 → 省 |
| 八、时序图（Mermaid **源码文本块**：端侧互动编排总时序 + 关键对象状态图，研发/测试向，见 §4.7） | 无复杂端侧编排的简单需求（无语音/流式/多端协同/复杂动效状态机）→ 省 |
| 上线计划与灰度策略 | 默认不写；小需求直接全量上线、无灰度 → 不出现 |
| 📎 附录（决策对齐表/产品风格定位等） | 默认不写；无决策项、无特殊风格约定 → 不出现 |

> **不新增独立的异常/边界章节（极度重要）。** 边界情况一律写进对应功能小节内的【边界说明】块（见 §2.3.1），跟着它所属的功能走。文档级不设「异常与边界处理」章。

> **编号说明：** 章节编号跟随实际保留的章节**连续重排**，不要因为省略了「四、业务流程图」就让正文出现"三、五"的跳号。即按保留章节重新顺序编号，但顺序仍遵循上表自上而下。

> **裁剪须先告知（极度重要）：** AI **不得默默省略章节**。在需求确认阶段（步骤一 1.3）必须先列出"本次 PRD 拟保留哪些章节、省略哪些、各自原因"，经用户确认后再撰写。详见 1.3.1。简单需求直接选定并简要告知即可，不必逐章征询。

**③ 各模块的固定表头（列名与列数不可改）：**

| 模块 | 固定格式 |
|------|----------|
| 📋 项目信息 | 独立**双列**表格（字段 \| 值）。常用字段：项目名称、版本号、文档负责人、需求状态、目标用户、涉及端、功能入口、关联文件；业务专有字段按需增行 |
| 📝 版本记录 | 版本 \| 日期 \| 修订人 \| 修订说明（新版本在上）。修订说明写「改了哪些章节 + 为什么 + 影响谁」，不写"优化体验"这类无信息量的描述 |
| 三、需求概述（功能清单） | ① 范围块（见 ⑤）→ ② 功能清单表：模块 \| 一级功能 \| 说明 → ③ 跨页共享规则表（按需，见 §2.3.1 ③） |
| 六、详细方案 | h3 一级模块 + h4 二级功能 + `section.fn`（需求描述/流程说明/界面原型/页面元素，详见 §2.3） |
| 七、数据埋点 | 序号 \| 埋点名 \| 埋点中文名 \| 埋点类型 \| 埋点参数 \| 参数值（详见 ⑨） |
| 八、时序图 | 可复制的 Mermaid **源码文本块**，按需（详见 §4.7） |

> 同一模块跨多行时用 `rowspan` 合并单元格。主色可随需求、品牌与产品定位调整（见 §2.5），**但表头文案和列数不能改**。

**④ 需求目标怎么写（极易写歪）：**

- **先写用户获得的结果和业务价值，再写衡量方式。** 不要用"完成开发""新增入口""上线 XX 功能""跑通并验证"这类**实现动作/任务清单**替代目标——那是任务，不是目标。
- 能量化的目标写成一张表，字段固定为：**用户结果 \| 衡量指标 \| 统计口径 \| 预期方向 \| 目标值**。
  - 统计口径写清分子分母或观察方式（如"提交成功次数 / 进入提交流程次数"）。
  - **基线和具体目标值没有真实数据时留空或写「待基线确认」，绝不编造**（不许出现"提升 30%"这种拍脑袋数字）。
- 不能直接量化的目标，写成**可观察、可验收的结果**，避免"提升体验""赋能业务""增强心智"等无判据表述。
- **正反对照（照这个改）：**

  | | 写法 |
  |---|---|
  | ❌ 反例 | "本期目标是**跑通并验证**：从内容列表页进入、权限前置、发布后产出数据报告的完整链路；四类审核结果判断准确；发布引导不重复打扰；异常都有兜底" |
  | ✅ 正例 | 总目标：**让创作者一次把内容发出去，减少发布中途的放弃**。<br>表：用户结果=创作者愿意把一篇内容写完并发布 \| 衡量指标=发布完成率 \| 统计口径=成功发布数 / 进入发布流程数 \| 预期方向=↑ \| 目标值=待基线确认<br>用户结果=发布过程不再卡顿 \| 衡量指标=平均发布耗时 / 中途退出率 \| 统计口径=从进入发布到成功的时长中位数 / 退出数 ÷ 进入数 \| 预期方向=↓ / ↓ \| 目标值=待基线确认 |

  > 反例里的"四类审核结果判断准确""不重复打扰"是**验收条件**，不是目标——它们该进 §5.2 检查清单和对应功能节的【功能逻辑】/【边界说明】，不该占着需求目标这一章。
- 需求背景里引用数据时，同样标注事实来源；没有验证过的增幅不要写进文档。

**⑤ 需求概述（功能清单）怎么写：**

这一章不只是"功能列表"。按需包含六块，顺序固定：

1. **范围块（建议保留）——把"做什么 / 不做什么"写死。** 这是 PRD 里最能防扯皮的内容，也是步骤一 1.3 反向确认里"**不做**：xxx"唯一的落地点——**确认完不落进文档，就等于没确认**。
   - 用两个独立标题进目录：`h3 3.1 本期范围`、`h3 3.2 本期不做什么 / 暂不展开`；各自下方用 `.scope-card` / `.risk-card` 的 `<ul>` 承载条目，不再用 `<b>` 充当标题。
   - 「本期范围」：这次交付覆盖哪些模块/端/场景（1–5 条）。「不做什么 / 暂不展开」：明确本次**不做**的相邻功能，以及**留到后续**的部分（1–5 条），写清"为什么这次不做"；这些条目是列表，不升级成小标题。
2. **术语说明（按需）**——本需求里会歧义、新人看不懂的名词，用 `h3 3.3 术语说明` + 小表承载（表头固定 `名词术语 | 说明`）；只写本需求中的含义，不抄百科，通用词不写。
3. **角色说明（按需）**——涉及多角色或权限差异时，用 `h3 3.4 角色说明` + 小表承载（表头固定 `角色 | 说明 | 权限差异`）；单角色且无权限差异可省，省略后后续编号顺延。
4. **整体流程（按需）**——用 `h3 3.5 整体流程` + 3–6 步编号段落写清主线（入口 → 关键动作 → 分支/确认 → 结果）；有复杂分支时另配「业务流程图」章节，本节只保留主线，两处口径必须一致。
5. **功能清单表**（表头固定 `模块 | 一级功能 | 说明`）——本期交付的功能全景。
6. **全局说明（按需）**——跨页共享的规则（奖励档位、计费口径、权限矩阵、频控、名额等）与被上提的规则集中在 `h3 3.6 全局说明` 下，用规则小表承载，供详细方案各功能节引用。详见 §2.3.1 第三步。

> 若省略「需求概述」整章，**范围块与全局说明要挪进「一、需求背景」之后再省**——功能清单表可以省，但"不做什么"和"共享规则"不能省，它们是详细方案的前提。

**⑥ 需求背景怎么写（三段式）：**

按这个顺序写，一段一句主旨即可，不要写成流水账：

1. **谁在什么场景遇到什么问题** —— 具体到角色与时机（如"新注册的创作者，首次发布内容时"），不写"用户希望更好用"这类泛化描述。
2. **造成什么影响** —— 对用户、对业务各是什么损失（如"用户在发布中途放弃，运营看不到内容为什么没发出去"）。
3. **证据是什么** —— 数据、用户反馈、竞品做法、调研结论；**没有证据就明说"暂无数据支撑，本次基于 XX 判断"**，不要编。有数据时补一行「事实来源：…」。

**⑦ 一节 = 一个界面（极度重要）：**

详细方案按「一级模块 → 二级功能」分节，**一个 `section.fn` 对应一个界面或一个状态变体**，不是"一个操作"、也不是"一个功能包"。判定：**这一节的【界面原型】块能不能放出一张对应的图？** 放不出来说明粒度错了。

- 一个二级功能若跨多个界面（如"签到"含 签到页 + 签到成功弹层 + 补签弹层），**拆成多个 `section.fn`**，每节一个界面/状态，【界面原型】块各放各的图。
- 同一个界面的多个状态变体（未解锁/已完成）算**同一节**，在【页面元素】里逐状态说明，【界面原型】块放该界面的图或对应状态 hash。
- 一级模块用 `h3` 承载，其下每个二级功能一个 `h4` + 一个 `section.fn`；**不要为了少写几节把多个界面塞进一节**——那会让界面原型无处可放、评审者也无法按图核对。

**⑧ 结尾「待后续确认的产品口径」清单（建议保留）：**

PRD 全篇写"待确认"的地方（埋点字典未给、文案待定、规则待补、@某人），**在正文最后集中列一份清单**，每条写：事项 + 卡在谁那里 + 影响什么。

- 规范多处要求"没把握就写待确认"，但如果散落在各表格里，评审者要通读全文才能凑齐——集中列出才算真正"可跟进"。
- 迭代时据此一眼看出哪些问题已关闭、哪些还悬着；关闭的条目不删，标记「已确认：xxx」。
- 这一章**不占用章节编号**（不是"九、"），就是正文末尾的一个 `h3` 列表。

**⑨ 数据埋点怎么写：**

- 埋点名用**简短、可理解的英文 snake_case**：`button_click`、`answer_submit`、`report_view`。依据功能含义命名，避免无意义缩写。
- 通用事件（如 `button_click`）必须有已存在的参数能区分对象；否则加**简短业务前缀**避免歧义（如 `paper_upload_click`）。
- 参数与参数值**优先沿用用户提供的埋点字典或参考文档**。缺少参考时可以询问一次；用户暂未提供就写「待确认」，**不猜字段名、不编枚举值**。
- 埋点类型要区分**曝光 / 点击 / 提交结果**等实际触发点——**点击 ≠ 成功结果**，两者需要分别埋点时就分两条。
- 每行六列都要填。参数或参数值暂缺时，在对应格里写「待确认（用户提供参考）」，**不要留空格**——空格分不清是"没有"还是"漏了"（校验脚本会把空列当错误）。

### 2.3 详细方案分节格式

详细方案**不再用一张大表格**，改为「一级模块 → 二级功能」两级小节，每个二级功能一节，节内按固定分块展开（分块写法见 §2.3.1）：

```text
六、详细方案
  6.1 设备列表（h3，一级模块）
    6.1.1 设备列表页（h4，二级功能）
      <section class="fn" data-preview="devices">
        【需求描述】【流程说明】【界面原型】【页面元素】+ 按需块
      </section>
    6.1.2 下线确认弹层（h4，二级功能）
      <section class="fn" data-preview="confirm">…
  6.2 被挤下线提示页（h3）
    6.2.1 被挤下线提示页（h4）
      <section class="fn" data-preview="kicked">…
```

- **h3 = 一级模块，h4 = 二级功能**，沿用 6.1 / 6.1.1 层级编号；一个二级功能跨多个界面时拆成多个 `section.fn`（各带独立 h4，如 6.1.2、6.1.3）。
- **每个 `section.fn` 必须带 `data-preview="<对应原型页 value>"`**，供 §2.6 ⑧ 的滚动联动定位。新增功能节必须同步补这个属性（见 §5.3 第 15 项）。
- **【界面原型】两种形态都合法，按素材实际情况选，不强制把截图换成 iframe：**
  - **高清截图**：`<img class="proto-shot" src="../原型截图/xxx.png" alt="…" width="1672" height="941">`。**`width`/`height` 写真实像素值**（避免加载抖动，也让 §2.8 复制出图时尺寸正确）。原型链接只在项目信息表保留，图片下方不再输出「打开可点击原型」。
  - **可交互 iframe**：等比缩放容器包裹，写法见 §3.3。
- **兼容说明：** 旧的「一级模块｜二级功能｜原型｜描述」四列 `table.scheme-table` 写法已废弃，校验器会直接报错；历史 PRD 迁移时按本节结构重排。

#### 2.3.1 功能小节结构化分块（必做）

> 每个 `section.fn` 按「页面」维度写，采用**固定分块结构**：块标题用 `h5` 小标题（不加方括号），块内条目用无序列表 `<ul><li>`，块与块之间空一行。先讲清楚这个界面「是什么」，再放流程图与原型的图，最后登记元素与规则。**废弃旧的 `0、功能说明 / 1、xxx` 松散编号叙述法，也废弃四列大表格里的「描述单元格」写法。**

**写之前先按下面 ①②③ 三步判定每个功能节该写哪些块——不要每节都写满：**

> **核心原则：一个块只写"属于这一页的东西"。** 判断某条规则该不该进这一节的【功能逻辑】，只问一个问题——**把这一页删掉，这条规则还成立吗？**
> - **仍成立**（规则属于整条业务链路，只是恰好在这页被触发）→ **不属于本页**，上提到「三、需求概述」的规则表（见 ③），本节最多留一句引用。
> - **不成立**（离开这页就无从谈起）→ **属于本页**，写进对应块。
>
> **典型的"其实不属于本页"的规则**（最容易被每页抄一遍）：签到阶梯 `1/3/7 天`的奖励档位、累计型成长值/积分/额度的增减口径、奖励发放与到账时机、跨端或跨角色的权限矩阵、全局频控与限额。**这类规则只在一处写全（需求概述的规则表），各功能节不重复抄写，需要时用一句"奖励档位见 3.6 规则表"带过。**

**① 四个必出块（每节都有，没有例外，顺序固定；块标题用 `h5`，不加【】）：**

| 顺序 | 分块 | 写什么 |
|------|------|--------|
| 1 | 需求描述 | 这个界面「是什么」：页面用途、入口来源、核心动作，无序列表 1–3 条；页面级刷新/进入方式优先写在这里；确有需要单列的页面级交互，写在【页面元素】表格下方的 `页面级交互：…` 段落，不放进元素表行；不写交互细节（细节进元素表） |
| 2 | 流程说明 | 该功能流程的**实际渲染图**：Mermaid 流程图做成 `流程图/` 下的 flow HTML，用 iframe 嵌入（写法见 §3.3），节点覆盖每个分支与结果；**禁止只写文字步骤或用「见上文」占位**。单步无分支的功能画最小流程（进入 → 完成）即可，但不能没有图。**确实画不出图时，在同一块内改用分步文字（进入 → 操作 → 结果，分支分别成条），并在评审中说明原因；图和文字二选一，不并存** |
| 3 | 界面原型 | 该界面的高清截图（`img.proto-shot`）或可交互 iframe，写法见 §2.3；一节一张对应的图，原型链接只在项目信息表保留 |
| 4 | 页面元素 | 该页面**所有**元素自上而下登记为固定五列表（`元素名称｜类型｜长度范围｜元素说明｜交互说明`，写法见 ④）：布局区块、控件、文案、数据展示、入口/悬浮件；**每个弹层单独占一行并命名**。要求评审者只读这一块就能在脑中还原整个页面 |

> **交互不再单独成块。** 独立【交互说明】分块已废弃——元素自己的交互写进元素表对应行的最后一列（「操作 → 结果」句式；提到弹层必须使用表中登记的弹层名，禁止裸写"弹层"；无交互的元素留空）。**页面入口与进入后的整页刷新优先写进「需求描述」；确有必须保留的页面级交互，写在【页面元素】表格下方，以「页面级交互：」开头的独立段落呈现（如 `<p>页面级交互：进入页面自动刷新列表。</p>`），严禁作为元素表的一行。**
>
> **界面原型与页面元素并排成一行（原型 1/3、页面元素 2/3）：** 用 `table.pe-split` 两列承载，左列 `33.33%` 放【界面原型】，右列 `66.67%` 放【页面元素】（元素表及其下方的页面级交互段落）。两块仍各是一个 `.desc-block`（h5 标题不变），分别包在左右 `<td>` 内，**页面内不要上下堆叠**。通用「一键复制全文」会把这一行合并成无嵌套表格的扁平结构，供钉钉/Word 使用。**飞书粘贴会丢弃表格单元格内的图片，因此飞书交付必须使用 §2.10 的「同步到飞书」OpenAPI 路径，不能靠剪贴板，也不能要求用户手动拖图补图。**

**② 按需块，逐条对照"本页是否真的有"再决定写不写。判定条件不成立就整块不出现——不写"无"，不写"同前文"，不为了格子整齐补一句凑数。**

| 分块 | 写什么 | 出现条件（**同时满足**才写） |
|------|--------|------------------------------|
| 【功能逻辑】 | **仅属于本页**的规则：这一页自己的次数扣减、排序、命中/推荐、优先级、频控 | ① 该规则离开本页就不成立；② 不是跨页通用的业务链路规则（后者上提需求概述规则表） |
| 【边界说明】 | 该页面自己的边界情况逐条穷举：空态、极值/上限、权限不足、网络异常、超时、重复操作、并发冲突 | 本页确实存在边界场景（几乎每一页都有，但只写本页的，不要说"同其他页"） |
| 【数据与内容规则】 | 展示内容的产品口径：数据从哪来（用户视角）、取数/排序规则、示例数据口径 | 列表页、报告页等**数据驱动**页面。纯操作页（表单、设置）不写 |
| 【前置条件与权限】 | 进入本页/触发本功能的前置条件：登录态、剩余额度、地区/语言设置、角色可见性差异 | 本页有准入门槛或角色差异。**全局权限矩阵属于需求概述规则表，不在此重复** |
| 【文案规范】 | 关键文案的**确切措辞**：按钮文字、Toast、空态文案、弹窗标题/正文 | 文案需要精确锁定时。**逐字文案已在【页面元素】写全的，此块不重复**，只写需要额外锁定的动态文案（含变量的、多分支的） |
| 【策略说明】 | 分层/分流、灰度人群、投放与召回条件等策略参数 | 本功能由策略驱动、且策略参数需要产品定值。纯展示性描述不写 |

> **不写"同前"**。功能节会被单独复制进评审文档，读者可能只看这一节。"同上""详见 1.2"这类指代会让评审者来回翻页。
>
> **【功能逻辑】写得太满是最常见的两种走偏**：一是把跨页共享的链路规则每页抄一遍（该上提）；二是把实现细节写进来（属于 ⑤ 的禁令，该删）。**一个功能节同时出现四个以上按需分块，就该回头核一遍——大概率混进了不属于本页的内容。**

**③ 跨页共享规则上提到「三、需求概述」。** 被上提的规则在概述章节用 `h3` + 小表承载（如 `3.6 签到奖励档位`），详细方案各功能节只引用不展开。这样改规则时只改一处，也不会出现三个页面的数字对不上。

**④ 【页面元素】固定五列表；不写像素尺寸；弹层必须带名（最常见的翻车点）：**

【页面元素】一律用 `table.element-table`，表头固定为 **元素名称｜类型｜长度范围｜元素说明｜交互说明**——前两列说"是什么"，第三列说"多长"，第四列把默认值、内容形态、来源、显隐、状态全部说清，最后一列说"怎么动"，一个元素一行：
- **类型用受控词表**：页面 / 导航 / 按钮 / 文字 / 图标 / 图片 / 输入框 / 列表 / 卡片 / 标签 / 弹层 / Toast / 悬浮件 / 其他；拿不准就选最接近的一项，不要自造类型。
- **长度范围**：字符数、行数、条数上限，写 `[3,20]` / `≤12 字` / `最多 2 行`；不限就留空。
- **元素说明**：把旧「格式 / 默认值 / 备注」三列合并成这一列——内容形态（字符 / 数字 / 枚举 / 时间 / 图片 / 复合：列表项、卡片、标题+正文+按钮）、数字类单位（如「金额，单位：元」）、默认值与初始选项（如「默认空」「默认选中第一项」）、来源（取系统机型名）、位置（导航栏左侧）、显隐条件（仅其他设备卡片展示）、状态与截断规则（超长省略、置灰）、与其它元素的联动；多条用 `<p>` 分行。**不再单设「格式」「默认值」列，默认值必须写进这一列。**
- **无内容的格子留空**，不写「无」「—」凑数。
- **不写像素级规格**：热区尺寸、图标 px、间距、圆角一律不写——**有 UI 设计稿就以 UI 为准**，PRD 只写内容与行为约束，评审对照 UI 稿，不靠 PRD 量尺寸。
- **交互说明列按「操作 → 结果」逐条写**，多条交互在单元格内用 `<p>` 分行；无交互的元素留空。
- **弹层必须登记并命名**：每个弹层单独一行，类型填「弹层」，名称以「弹层」结尾（如「下线确认弹层」「筛选弹层」）；一页有多个弹层就各占一行，按层级从上到下排列；**交互说明列每次提到弹层必须写登记名**，一页多弹层时不得泛指。
- **页面级交互不占元素表行**：确有必须单独说明的整页级交互（进入页面自动刷新、下拉刷新等），写在表格下方的独立段落，以「页面级交互：」开头；能并入「需求描述」的就并入，同一句不要两处重复。

HTML 结构固定为 `section.fn` + `.desc-block` 容器：
- 必出块顺序固定：需求描述 → 流程说明 → 界面原型 → 页面元素，按需块排在后面；块标题统一用 `<h5>`，**不写【】**；
- 【页面元素】块内放 `table.element-table`，交互写进最后一列，**不再设独立的【交互说明】块**；
- 其他块每条独立 `<li>`（块内用 `<ul>`）；**不再手工写「1、2、」编号**，需要顺序时用 `<ol>`；
- **禁止把多个条目拼成一个长段落**（`1、xxx；2、yyy；3、zzz` 挤在一行 = 不合格）。

```html
<section class="fn" data-preview="devices" id="fn-devices">
  <h4>6.1.1 设备列表页</h4>
  <div class="desc-block"><h5>需求描述</h5>
    <ul>
      <li>用途：展示当前账号所有已登录设备，支持将其他设备下线</li>
      <li>入口：个人中心 → 登录设备管理</li>
    </ul>
  </div>
  <div class="desc-block"><h5>流程说明</h5>
    <div class="fn-flow"><iframe src="../流程图/devices-flow-6.1.1.html" title="设备列表页流程说明" loading="lazy"></iframe></div>
  </div>
  <table class="pe-split"><colgroup><col style="width:33.33%"><col style="width:66.67%"></colgroup><tbody><tr>
  <td><div class="desc-block"><h5>界面原型</h5>
    <img class="proto-shot" src="../原型截图/devices.png" alt="设备列表页" width="1672" height="941">
  </div></td>
  <td><div class="desc-block"><h5>页面元素</h5>
    <table class="element-table">
      <colgroup><col style="width:96px"><col style="width:48px"><col style="width:88px"><col><col style="width:30%"></colgroup>
      <thead><tr><th>元素名称</th><th>类型</th><th>长度范围</th><th>元素说明</th><th>交互说明</th></tr></thead>
      <tbody>
        <tr><td>页面标题</td><td>文字</td><td>≤8 字</td><td>字符；居中；文案「登录设备管理」</td><td></td></tr>
        <tr><td>下线按钮</td><td>按钮</td><td></td><td>描边按钮；仅其他设备卡片展示</td><td>点击 → 弹出「下线确认弹层」</td></tr>
        <tr><td>下线确认弹层</td><td>弹层</td><td></td><td>复合：标题+正文+按钮；底部半屏；默认无选项；按钮「取消」「确认下线」</td>
          <td><p>点击「取消」→ 关闭「下线确认弹层」</p><p>点击「确认下线」→ 关闭「下线确认弹层」并提交</p></td>
        </tr>
      </tbody>
    </table>
    <!-- 可选：确有页面级交互才写，放在表格下方；不需要就整段删掉，不新增表格行 -->
    <p>页面级交互：进入页面自动拉取最新列表。</p>
  </div></td>
  </tr></tbody></table>
  <div class="desc-block"><h5>功能逻辑</h5>
    <ul><li>离开本页仍不成立的规则才写在这里</li></ul>
  </div>
</section>
```

元素表与小节样式并入正文 `<style>`（紧凑小表，不抢正文视觉）：

```css
#prdContent section.fn{margin:6px 0 22px}
#prdContent section.fn h4{margin:14px 0 8px;font-size:15px}
#prdContent section.fn h5{margin:12px 0 4px;font-size:13.5px;font-weight:700;color:var(--pm-heading)}
#prdContent section.fn .desc-block ul{margin:0 0 6px;padding-left:20px}
#prdContent section.fn .desc-block li{margin:0 0 3px}
#prdContent .fn-flow{border:1px solid var(--pm-line);border-radius:8px;overflow:hidden;background:#fff;margin:6px 0 2px}
#prdContent .fn-flow iframe{width:100%;height:340px;border:0;display:block}
#prdContent .pe-split{width:100%;table-layout:fixed;border-collapse:collapse;margin:0 0 8px}
#prdContent .pe-split>tbody>tr>td{vertical-align:top;padding:0;border:none}
#prdContent .pe-split>tbody>tr>td:first-child{padding-right:18px}
#prdContent .pe-split .proto-shot{width:100%;height:auto}
#prdContent .pe-split .prototype-frame{width:100%;max-width:100%}
#prdContent .element-table{width:100%;border-collapse:collapse;font-size:13px;margin:6px 0 2px;table-layout:auto}
#prdContent .element-table th,#prdContent .element-table td{border:1px solid var(--pm-line);padding:4px 6px;text-align:left;vertical-align:top;word-break:break-word}
#prdContent .element-table td:nth-child(2),#prdContent .element-table th:nth-child(2){white-space:nowrap}
#prdContent .element-table th{background:var(--pm-soft);font-weight:600;white-space:normal}
```

> 【流程说明】iframe 高度按图内容调整（340–1200px；超过 1200px 时允许 iframe 内部滚动，绝不裁节点）；流程图文件本身的页面外壳、主题、工具栏按 §4.1 生成，禁止直接截一张图代替。

**⑤ 硬性禁令（极度重要）：** 功能节内**不得出现任何技术接口说明**——不写 API 名称、请求参数、字段 key、错误码、表结构、缓存/存储方案。一律用产品语言表述：写「上传成功后当日剩余额度减 1」，不写「调用 quota/deduct 接口扣减」。技术字段只允许出现在数据埋点、研发向时序图等对应章节。

**⑥ 示例（一个功能节的完整形态）：**

```text
6.4.1 文件分析页（h4 + section.fn[data-preview="analysis"]）

需求描述（h5）
- 用途：展示分析额度与历史记录，发起新的文件分析
- 入口：底部导航「分析」

流程说明（h5；嵌入 流程图/文件分析-flow-6.4.1.html 的渲染图，覆盖上传、分析中、完成/失败分支）

界面原型（h5）
（原型截图 或 可交互 iframe）

页面元素（h5）
（五列表，一个元素一行；长度进「长度范围」，形态/默认值/补充信息全进「元素说明」，交互写最后一列；弹层单独登记并命名）

| 元素名称 | 类型 | 长度范围 | 元素说明 | 交互说明 |
|---|---|---|---|---|
| 顶部导航栏 | 导航 | | 复合：标题+返回按钮；标题「文件分析」 | 点击返回 → 回到上一级 |
| 额度卡片 | 卡片 | | 复合：文案+数字；文案「你的分析剩余额度」+剩余次数「8/10」 | |
| 分析历史列表 | 列表 | 最多 50 条 | 复合：文件名+状态标签+日期；按创建日期倒序 | 点击列表项 → 进入该文件的分析报告页 |
| 悬浮上传按钮 | 按钮 | | 图标「＋」；右下角常驻 | 点击 → 打开「选择文件类型弹层」 |
| 选择文件类型弹层 | 弹层 | | 复合：选项列表；底部半屏；选项 PDF / Word / 图片；单选必选，默认不选中 | 点击选项 → 选中并关闭「选择文件类型弹层」；点击遮罩 → 关闭「选择文件类型弹层」 |

功能逻辑（h5）
- 分析历史仅展示当前用户自己的记录，按创建时间倒序
- 单次分析任务未结束前，再次上传入口置灰（避免并发消耗额度）

边界说明（h5）
- 无历史记录 → 展示空态插画+文案"暂无分析记录"+上传引导按钮
- 剩余额度为 0 → 上传按钮置灰，点击 Toast 提示"今日额度已用完"
- 网络异常 → 列表加载失败，展示重试按钮
```

> 注意这个例子**没写**"分析扣减 1 次额度"这类规则放在【功能逻辑】里——那是跨页共享的计费口径，正确位置是需求概述的规则表（见 ③），本页只写"再次上传置灰"这种离开本页就不成立的行为。

> **一致性联动：** 原型 ↔ PRD 对齐（3.1 第12条、3.6 自查）以元素表的「长度范围 / 元素说明 / 交互说明」各列与【流程说明】中流程图的节点为对照基准；【边界说明】就是这份 PRD 里边界情况的**唯一归属地**（不再有文档级异常章节），与时序图的异常 Note（若保留）保持口径一致。

### 2.4 写作风格

- 先图（原型）后文
- 逐条编号描述交互规则；详细方案各功能小节一律按 §2.3.1 的【】分块结构组织
- **极度重要（全文档可编辑）：** PRD **整篇正文**都要能在浏览器里直接改——不再只让「描述」列可编辑。具体的可编辑范围、排除项、表格增删行与行列拖拽，全部由 **§2.7 通用编辑模块** 统一实现并固化为必做项；§2.4 这里只描述配套的保存动作。
- **极度重要：** 必须在 HTML 底部插入“悬浮动作面板”，代码大纲如下（AI需补全标准JS）：
  1. 编辑变更追踪：所有可编辑块的 `blur` 事件，如内容相对 `data-original` 被修改，则为该块加 `data-changed="true"` 属性和绿色 `edited-cell` 高亮类（追踪逻辑由 §2.7 模块统一提供，无需另写）。
  2. 页面左下角的悬浮 `.copy-all-fab` 固定一个「📋 一键复制全文」按钮（实现见 §2.8），页面右下角 `.fab-group` 保留「双栏预览」+「💾 保存并通知AI」。页面底部 `.feishu-sync-fab` 居中放「同步到飞书」按钮，下方 `.feishu-sync-result` 显示同步结果与文档链接（实现见 §2.10）；四个区域互不遮挡，双栏打开时只调整右侧 `.fab-group`。
  3. 点击保存按钮时，抓取 `document.documentElement.outerHTML` 并调用系统的文件保存句柄直接物理存档覆盖当前 PRD HTML 文件。**因为保存抓的是 `outerHTML`，§2.7 把列宽/行高写成 inline px、把编辑写回 DOM，保存即自动持久化，无需额外存储逻辑。**
- 黄色高亮标注关键变更点（用 `.alert` 样式块）
- **重点靠"适量"标出来，不是靠全段加粗。** 只给关键业务规则、门槛数值、关键状态、数量限制和风险点加粗或高亮；整段加粗等于没有重点。
- 必须覆盖边界情况——写进对应功能的【边界说明】（§2.3.1），不另起文档级异常章节。
- **不编造数据。** 背景/目标里引用的数字要么有出处（补一行「事实来源：…」），要么写「待基线确认」；不写未经验证的增幅。

### 2.5 版式与表格排版

**① 页面版式与字体：**
- 正文默认最大宽度 `1400px`；正文容器 `#prdContent` 约 `1336px`。双栏打开时右侧面板约 `520px`（见 §2.6）。
- 正文、图表标签、表单与按钮**优先使用 `Microsoft YaHei` / 微软雅黑**，后面跟上通用中文后备字体：
  ```css
  body { font-family: "Microsoft YaHei", "微软雅黑", "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", sans-serif; }
  ```
  Mac 上通常没装微软雅黑、会落到后备字体——**如实说明即可，不要谎称"与 Windows 完全一致"**。
- 标题层级固定：`h1.doc-title` 30px/800，`h2` 21px/800 且带 `border-left:5px solid var(--pm-accent)` 的章节竖线，`h3` 16px/700。表头浅底、表体白底，保持参考 PRD 的边距与信息密度。
- 标题下方 `p.doc-sub` 写「目标用户 · 涉及端 · 版本号」一行副标题。

**② 主色用 CSS 变量收口（可随需求/品牌调整，但只改颜色、不改结构）：**
```css
:root{
  --pm-accent:#5b5bd6;                                            /* 唯一需要改的主色 */
  --pm-ink:#1f2937;
  --pm-heading:color-mix(in srgb, var(--pm-accent) 38%, #1f2937); /* 标题色 */
  --pm-line:color-mix(in srgb, var(--pm-accent) 13%, #fff);       /* 表格描边 */
  --pm-soft:color-mix(in srgb, var(--pm-accent) 9%, #fff);        /* 表头浅底 */
  --pm-panel:520px;
}
```
> 换主色只改 `--pm-accent` 一处，标题色/描边/表头底色跟着推导，不用逐处调。**表头文案与列数不允许跟着改**（见 §2.2 ③）。

**③ 文档级 `<style>` 的位置（配合一键复制全文）：** 把这份文档专属的 `<style>` 放在 `<main id="prdContent">` **内部的第一个子元素**，而不是 `<head>` 里。§2.8 复制全文抓的是 `#prdContent` 的 HTML，样式在容器内才会被一并带走，供钉钉/Word 等通用目标使用。飞书单元格内图片仍会被 HTML 导入丢弃，飞书并排交付必须走 §2.10。全局交互骨架的样式（悬浮按钮、侧栏、拖拽手柄）仍留在 `<head>`，避免被复制出去。

**④ 表格：**
- 表格使用 `table-layout: fixed`
- 各表推荐列宽（用 `<colgroup><col>` 承载，便于 §2.7 拖拽时改 `col.style.width`）：

  | 表 | 列宽 |
  |---|---|
  | 项目信息 `.meta-table` | 首列 `160px`，值列自适应 |
  | 版本记录 `.version-table` | `90px / 120px / 120px / 自适应` |
  | 页面元素 `.element-table` | `96px / 48px / 88px / 自适应 / 30%`（名称｜类型｜长度范围｜元素说明｜交互说明） |
  | 数据埋点 `.tracking-table` | 序号 `65px`、埋点名 `145px`、埋点类型 `90px`，其余自适应 |
- **不要**用 CSS `resize`（`resize:both/horizontal`）来调列宽行高——它会留拖拽残影、破坏表格截图。列宽/行高改用 **§2.7 的专用拖拽手柄**：手柄 `hover` 才出现、拖拽写 **inline px** 尺寸随 `outerHTML` 持久化、鼠标移开即隐藏，静态截图保持干净。
- `td` 设置 `word-break: break-word` 避免文字溢出
- **极度重要（原型预览体验）：** 【界面原型】若用 iframe，不要按原始尺寸硬塞，尤其是 16:9 桌面端或工作台原型——必须用"等比例缩放容器"包裹（见 §3.3）。若用高清截图，给 `img.proto-shot` 设 `max-width:100%; height:auto`，并保留真实 `width`/`height` 属性。

### 2.6 右侧双栏交互原型预览（必做）

> **背景（踩坑记录）：** 这套右侧「交互原型预览」面板过去只存在于少数历史 PRD 成品里，未沉淀成规范，导致从零写 PRD 时容易漏掉（2.4 又只让放保存按钮）。**故在此固化为必做项：每份 PRD 都要内建该面板。** 它与「六、详细方案」功能节里的【界面原型】（截图/小 iframe）不同，这是一个全局常驻、可切页、可缩放的活预览 dock。

**目标：** PRD 左侧正文 + 右侧一个可关闭的深色面板，面板内嵌**活的原型 iframe**，用顶部下拉切换页面/场景，支持拖拽改宽，整体等比缩放。**双栏默认关闭**——PRD 打开时是干净的正文阅读态，原型面板由用户点右下角「双栏预览」主动打开。理由：多数人打开 PRD 是为了读需求，不是为了看原型；默认展开会挤掉正文宽度、并在每次滚动时重载 iframe，反而干扰阅读。

**① HTML 结构：**
- **`<body>` 不带 `dual-pane`（默认关闭）。** 只有用户点开关、或 §2.6 ⑩ 的深链接命中时才加上。**不要因为原型目录里有文件就自动打开**——面板内容与正文宽度是两件事。
- `.prototype-sidebar`（`position:fixed; right:0; top:0; height:100vh; 深色 #1a1a2e; flex 纵向`）内含：
  - `.sidebar-header`：`✕` 关闭按钮（`onclick="toggleDualPane()"`）+ 标题「交互原型预览」。
  - `.preview-context`：一行说明（如收口范围、或"完整交互依赖后端、静态预览仅还原界面"等真实约束，**不夸大成全功能可跑**）。
  - `.page-selector > select#pageSelect`（`onchange="switchPage(this.value)"`）。
  - `.preview-zoom`：一行缩放控件 `－ / 百分比 / ＋ / 适配`（详见 ⑨）。
  - `.device-shell > .device-wrapper > iframe#prototypeFrame`。
  - `.prototype-resizer`：面板左缘竖向拖拽手柄。
- `.fab-group`（`position:fixed; right:28px; bottom:28px`）：含「双栏预览」开关按钮 +「💾 保存并通知AI」按钮。**双栏打开时整组右移**到面板左侧：`body.dual-pane .fab-group { right: calc(var(--panel-w) + 28px); }`。（即 2.4 的保存按钮并入此 fab-group，不再单独悬浮。）
  - **开关按钮的两个状态都要有明确文字**，不要只靠颜色区分：关闭态显示「双栏预览」，打开态显示「收起预览」（或加 `aria-pressed`）。用户不知道当前是开还是关时，面板会被当成 bug 而不是功能。

**② CSS 关键：**
- `:root { --panel-w: 520px; }`
- `body.dual-pane { margin:0!important; max-width:none!important; padding-right: calc(var(--panel-w) + 36px); }`（正文让出右侧面板宽度）
- `body.dual-pane .prototype-sidebar { display:flex; }`（默认 `.prototype-sidebar{display:none}`）
- **`.device-wrapper iframe { transform-origin: top left; }` 只在 `.dual-pane` 下才需要**——面板关闭时 iframe 不渲染，`scalePreview()` 里对 `clientWidth` 为 0 的 `shell` 要有兜底（见 ③ 的 `Math.max(120, ...)`，别算出 `scale:0` 把 iframe 缩成一条线）。
- `.device-wrapper iframe { transform-origin: top left; }`、`.device-shell { overflow:auto; }`（竖屏长页可滚）
- **`.device-wrapper { flex: 0 0 auto; }`（极易漏，漏了缩放就是坏的）**：`.device-shell` 通常是 `display:flex` 居中，而 flex item 默认 `flex-shrink:1` —— JS 明明把 wrapper 设成 1170px，实际渲染仍被压回 480px，于是**放大后既不出滚动条、原型还被裁掉一半**。实测踩过：必须显式禁止收缩。放大后若还想从顶部开始看，配 `.device-shell { align-items:flex-start; }`。

**③ JS 关键（内嵌 PRD 底部）：**
```js
// 每项：{value,label,url,w,h}。url 指向可寻址原型；w/h = 该页逻辑尺寸
const CATALOG = [ { value:'p1', label:'P1 · xxx', url:'../原型/xxx-prototype.html#p1', w:375, h:812 }, /* ... */ ];
let previewPage = CATALOG[0].value;
let previewZoom = null;   // null = 适配宽度；数字 = 手动缩放倍率（见 ⑨）
function currentCfg(){ return CATALOG.find(o=>o.value===previewPage) || CATALOG[0]; }
function scalePreview(){
  const shell=document.querySelector('.device-shell'), wrap=document.getElementById('deviceWrapper'), frame=document.getElementById('prototypeFrame');
  const cfg=currentCfg(), innerW=Math.max(120, shell.clientWidth-40);
  const fit=innerW/cfg.w, scale=(previewZoom==null)? fit : previewZoom;
  frame.style.width=cfg.w+'px'; frame.style.height=cfg.h+'px'; frame.style.transform='scale('+scale+')';
  wrap.style.width=Math.round(cfg.w*scale)+'px'; wrap.style.height=Math.round(cfg.h*scale)+'px';
  const lab=document.getElementById('previewZoomLabel');
  if(lab) lab.textContent=Math.round(scale*100)+'%'+(previewZoom==null?' · 适配':'');
}
function switchPage(v){
  previewPage=v; const sel=document.getElementById('pageSelect'); if(sel) sel.value=v;
  if(!document.body.classList.contains('dual-pane')) return;          // 关闭态只记状态，不加载 iframe
  const f=document.getElementById('prototypeFrame'); if(f) f.src=currentCfg().url;
  requestAnimationFrame(scalePreview); setTimeout(scalePreview,350);
}
function toggleDualPane(){
  const on = document.body.classList.toggle('dual-pane');
  const btn = document.getElementById('dualPaneToggle'); if(btn) btn.textContent = on ? '收起预览' : '双栏预览';
  if(on){ const f=document.getElementById('prototypeFrame'); if(f && !f.src) f.src=currentCfg().url;   // 首次打开才加载 iframe，关闭态不加载
          requestAnimationFrame(scalePreview); setTimeout(scalePreview,350); }
}
// 拖拽 .prototype-resizer 改 --panel-w（clamp 如 380..min(900, innerWidth-360)）后 scalePreview()
window.addEventListener('resize', scalePreview);
// 默认关闭：load 时只准备下拉，不加载 iframe、不加 dual-pane。深链接 #preview=<page> 才自动打开（见 ⑩）
window.addEventListener('load', ()=>{ /* renderSelect() */ const m=location.hash.match(/preview=([\w-]+)/); if(m){ previewPage=m[1]; toggleDualPane(); } });
```

> **默认关闭的实现要点：** iframe 的 `src` 在关闭态**留空**（首次打开才赋值），否则面板不显示、原型却在后台加载，白吃资源；`switchPage()` 在关闭态只更新 `previewPage` 变量、不动 `src`。⑧ 的 scroll-spy 已限定 `body.dual-pane` 才生效，无需再改。

**④ 横屏适配（极度重要）：** 16:9 桌面端或工作台原型逻辑尺寸可用 `w:1280,h:720`；竖屏/手机页用自身尺寸（如 `375×812`）；报告等长页用其真实高度（如 `480×1360`）。各页按面板内宽 `scale`，`.device-shell` 溢出可滚，**不要把横屏页硬塞成手机竖屏**。

**⑤ iframe 取材：** 优先指向**可按 hash/场景寻址**的原型（`prototype.html#page-id`）。若真实产品依赖后端无法静态运行（如实时音视频或硬件协同链路），可指向「截图版/状态版」HTML（每场景一个 hash，活 DOM 还原 UI），并在 `.preview-context` 据实说明交互限制。

**⑥ 与 3.4.2 联动：** 原型内切页时 `postMessage({type:'page-changed',page})`，PRD 既有监听同步 `#pageSelect`（向后兼容）。

**⑦ 裁剪与迭代：** 仅 1 个原型页时可省下拉、只留单页预览，但**面板本身必须内建**（只是默认收起）；新增页必须同步往 `CATALOG` / `#pageSelect` 加项（见 5.3 第 15 项「PRD 双栏预览下拉项」）。

**⑧ 滚动联动 / scroll-spy（必做）：** 左侧正文滚到某模块，右侧交互预览**自动切到该模块对应的原型页**（滚到「界面1」→预览定位界面1，滚到「界面3」→跟随切界面3），不用手点下拉。
- **取材：** 给「六、详细方案」**每个 `section.fn`** 加 `data-preview="<CATALOG 里对应页的 value>"`。新增功能节时必须同步补这个属性（并入 5.3 迭代清单）。选择器相应用 `#prdContent [data-preview]`，节与内部元素两种写法都能命中。
- **激活判定：** 监听 `window` 滚动（`requestAnimationFrame` 节流），取视口上方约 35% 处「激活线」**之上最后一个** `data-preview` 元素为当前模块；`v !== previewPage` 时才 `switchPage(v)`（避免反复重载 iframe）；仅 `body.dual-pane` 打开时生效。
- **不与用户打架：** 监听 `#pageSelect` 的 `change`，用户**手动选页**后短暂（~4s）暂停联动（`switchPage` 程序化改 `select.value` 不会触发 `change`，故自动切不会误锁）。

```js
function initPreviewScrollSync(){
  var nodes = Array.prototype.slice.call(document.querySelectorAll('#prdContent [data-preview]'));
  if(!nodes.length) return;
  var lockUntil = 0, sel = document.getElementById('pageSelect');
  if(sel) sel.addEventListener('change', function(){ lockUntil = Date.now() + 4000; });
  function pickActive(){
    if(!document.body.classList.contains('dual-pane') || Date.now() < lockUntil) return;
    var line = window.innerHeight * 0.35, current = null;
    for(var i=0;i<nodes.length;i++){ if(nodes[i].getBoundingClientRect().top <= line) current = nodes[i]; }
    if(!current) current = nodes[0];
    var v = current.getAttribute('data-preview');
    if(v && v !== previewPage) switchPage(v);
  }
  var ticking = false;
  function onScroll(){ if(ticking) return; ticking = true; requestAnimationFrame(function(){ pickActive(); ticking = false; }); }
  window.addEventListener('scroll', onScroll, { passive:true });
  window.addEventListener('resize', onScroll);
  pickActive();
}
// 在 window load 里：renderSelect(); switchPage(previewPage); initPreviewScrollSync();
```

**⑨ 预览缩放（必做）：** 只有「适配宽度」不够用——横屏 `1280×720` 缩进 520px 面板后细节看不清，也没法放大局部看某个控件。故面板内固定提供一组缩放控件。

- **控件形态沿用 §4.6 交互流程图那一组**（`－ / 百分比 / ＋ / 适配`），保持全 skill 一致；侧栏无下载需求，**去掉 §4.6 的 `📸`**。放在 `.page-selector` 与 `.device-shell` 之间，深色底细按钮，不与正文抢空间。
- **档位固定梯**：`25 / 50 / 75 / 100 / 125 / 150 / 200 / 300`（%）。`＋/－` 在梯上跳一格，clamp 在 25%–300%。「适配」把 `previewZoom` 置回 `null` 回到自适应。
- 从适配态第一次点 `＋/－` 时，以**当前适配倍率**为起点在梯上找下一格，不会突然跳到 100% 让画面猛跳。
- **溢出由已有的 `.device-shell{overflow:auto}` 承接**，滚动条即可平移。**前提是 ② 里的 `.device-wrapper{flex:0 0 auto}` 别漏**，否则 wrapper 被 flex 压回面板宽度、放大等于白做。**不做 §4.6 那种按住拖拽平移**——侧栏里的是活原型，拖拽会和原型自身的点击/滑动交互打架。
- **`Ctrl/⌘ + 滚轮`** 在 `.device-shell` 上缩放（`preventDefault`）。**如实记一条限制：指针悬在 iframe 内部时滚轮事件归 iframe 文档，父页收不到**，此时快捷键无效——所以**按钮是主路径、快捷键只是补充**，不要向用户宣传成"随处滚轮缩放"。
- **切页保留缩放模式**：`switchPage()` 与 ⑧ 的 scroll-spy 自动切页都**不重置** `previewZoom`（适配继续适配，手动百分比保持不变），规则简单可预期。拖 `.prototype-resizer` 改 `--panel-w` 同理：适配模式重算、手动模式保持百分比。
- **`previewZoom` 只存 JS 变量，不写进 DOM**（遵守 §2.7「不落 `data-*` 痕迹」的约定），保证 §2.4 保存与 §2.8 复制的产物干净。

```css
.preview-zoom { display:flex; align-items:center; gap:6px; padding:8px 16px; border-bottom:1px solid rgba(255,255,255,.08); }
.preview-zoom button { background:rgba(255,255,255,.08); color:#e8e6ff; border:1px solid rgba(255,255,255,.16); border-radius:6px; padding:3px 10px; font-size:12px; cursor:pointer; line-height:1.6; }
.preview-zoom button:hover { background:rgba(255,255,255,.18); }
.preview-zoom #previewZoomLabel { min-width:82px; text-align:center; font-size:12px; color:#b9b5e0; font-variant-numeric:tabular-nums; }
```

```html
<div class="preview-zoom">
  <button type="button" onclick="zoomPreview(-1)" title="缩小">－</button>
  <span id="previewZoomLabel">100%</span>
  <button type="button" onclick="zoomPreview(1)" title="放大">＋</button>
  <button type="button" onclick="fitPreview()" title="适配面板宽度">适配</button>
</div>
```

```js
const ZOOM_STEPS = [0.25,0.5,0.75,1,1.25,1.5,2,3];
function currentPreviewScale(){
  if(previewZoom!=null) return previewZoom;
  const shell=document.querySelector('.device-shell');
  if(!shell) return 1;
  return Math.max(120, shell.clientWidth-40)/currentCfg().w;   // 当前适配倍率
}
function zoomPreview(dir){
  const now=currentPreviewScale();
  let next;
  if(dir>0) next=ZOOM_STEPS.find(s=>s>now+1e-4);
  else      next=[...ZOOM_STEPS].reverse().find(s=>s<now-1e-4);
  previewZoom = next==null ? Math.min(3, Math.max(0.25, now)) : next;
  scalePreview();
}
function fitPreview(){ previewZoom=null; scalePreview(); }
// Ctrl/⌘ + 滚轮（限制：指针在 iframe 内时事件归 iframe，父页收不到）
document.querySelector('.device-shell')?.addEventListener('wheel', function(e){
  if(!e.ctrlKey && !e.metaKey) return;
  e.preventDefault();
  zoomPreview(e.deltaY < 0 ? 1 : -1);
}, { passive:false });
```

**⑩ 深链接（可选）：** 想让「详细方案」某个功能节【界面原型】的链接或外部消息直接把面板打开到某一页，用 `#preview=<page-id>` —— `load` 时命中就自动 `toggleDualPane()` 并切到该页（见 ③ 的 load 监听）。**这是唯一会自动打开面板的情形**，且必须由 URL 显式触发；不存在"原型目录非空就自动开"。

### 2.7 全文档可编辑 · 表格行列拖拽 · 全表增删行 · 撤销重做（必做）

> **背景（踩坑记录）：** 旧版只给「六、详细方案」描述列加 `contenteditable`、只有详细方案表能增删行；其余正文（背景/目标/版本记录/埋点…）在浏览器里都改不了，且 §2.5 旧规曾**禁用**列宽行高调整。**现固化为必做项：每份 PRD 都内建下面这套自包含的「通用编辑模块」**，一次性提供①全文档可编辑 ②全表增删行 ③列宽/行高拖拽 ④撤销/重做。模块**幂等、纯内嵌、无外部依赖**，直接整段贴进 PRD 底部 `<script>`（在保存按钮逻辑之前），无需逐个单元格手写 `contenteditable`。

**① 能力与边界**
- **全文档可编辑：** 自动给正文内容块（`td/th/p/li/h1~h4/.alert/blockquote/dd/dt`）加 `contenteditable` 并接管变更追踪（`blur` 后内容变化 → `data-changed="true"` + `.edited-cell` 高亮）。
- **reload 安全（极易踩坑）：** 「已接管」「原始内容」用内存态 `WeakMap`/`WeakSet` 守卫，**绝不把 `data-pm-tracked`/`data-original` 写进 DOM**——否则保存（`outerHTML`）后这些脏属性被存档，重新打开时守卫命中、`blur` 监听不再挂载，编辑高亮静默失效。仅 `contenteditable`、`data-changed`、`.edited-cell` 会随存档保留（前者保持可编辑、后两者作为评审标记，符合预期）。
- **排除项（保持交互骨架不被误编辑）：** 右侧 `.prototype-sidebar` 预览面板、`.fab-group`/`.save-btn(-container)`/`.dual-pane-toggle` 悬浮按钮、各拖拽手柄、`.pm-anchor`、`iframe`/`script`/`style`/`button`；**含 `img`/`iframe`/`table`/`video`/`canvas` 的容器（详细方案【界面原型】与【流程说明】无论用 iframe 还是截图 `<img>`）整体不接管**，避免原型/截图/流程图被改坏。
- **全表增删行：** 作用于**所有数据表**（版本记录/功能清单/详细方案/埋点…）。**表头行自动识别**：整行均为 `<th>`（含写在 `<tbody>` 里的表头行）或位于 `<thead>` 的行都不加增删/行高控件、仅用于列宽手柄定位。每个数据行首格 `hover` 出现 `＋`（下方插一行）/`－`（删除本行，留 1 行兜底）；新行克隆结构、**去掉 `id`/`rowspan`/`colspan`** 防重复 id、清空文本、自动接管编辑。
- **列宽/行高拖拽：** 表头每列右缘 `.col-resizer`（改 `<col>` 宽，下限 48px）、每数据行首格下缘 `.row-resizer`（改 `tr` 高，下限 24px）。手柄默认 `opacity:0`、`hover` 才显、写 inline px → 随 `outerHTML` 保存，且静态截图无残影。无 `<colgroup>` 的表会按表头单元格当前宽度自动补一个。
- **撤销/重做：** 上述所有操作都进同一个撤销栈，快捷键连续撤销/重做，详见 **⑤**。

**② CSS 关键（手柄一律 hover-only）：**
```css
.edited-cell { background:#e8f5e9 !important; }
.editable-table-wrap { position:relative; margin:14px 0; }
.editable-table-wrap > table { margin:0 !important; }
.pm-anchor { position:relative; }
.row-ctrl { position:absolute; left:-30px; display:flex; flex-direction:column; gap:3px; opacity:0; pointer-events:none; transition:opacity .15s; z-index:4; }
tr:hover > * .pm-anchor > .row-ctrl, tr:hover .pm-anchor > .row-ctrl { opacity:1; pointer-events:auto; }
.row-ctrl button { width:22px; height:18px; border:none; border-radius:5px; cursor:pointer; color:#fff; font-size:13px; font-weight:700; line-height:1; }
.row-add { background:#00b894; } .row-del { background:#e74c3c; }
.editable-table-remove { position:absolute; top:-12px; right:8px; z-index:5; border:none; border-radius:999px; background:rgba(231,76,60,.96); color:#fff; font-size:12px; padding:6px 10px; cursor:pointer; opacity:0; pointer-events:none; transition:opacity .15s; }
.editable-table-wrap:hover .editable-table-remove { opacity:1; pointer-events:auto; }
.col-resizer { position:absolute; top:0; right:0; width:9px; height:100%; cursor:col-resize; transform:translateX(50%); z-index:3; opacity:0; transition:opacity .15s; }
.col-resizer::after { content:''; position:absolute; left:4px; top:0; width:2px; height:100%; background:#00b894; opacity:0; transition:opacity .15s; }
th:hover .col-resizer, td:hover .col-resizer, body.col-resizing .col-resizer.active { opacity:1; }
.col-resizer:hover::after, body.col-resizing .col-resizer.active::after { opacity:1; }
.row-resizer { position:absolute; left:0; bottom:0; width:100%; height:9px; cursor:row-resize; transform:translateY(50%); z-index:3; }
.row-resizer::after { content:''; position:absolute; top:4px; left:0; width:100%; height:2px; background:#00b894; opacity:0; transition:opacity .15s; }
.row-resizer:hover::after, body.row-resizing .row-resizer.active::after { opacity:1; }
body.col-resizing, body.row-resizing { user-select:none !important; }
body.col-resizing { cursor:col-resize !important; } body.row-resizing { cursor:row-resize !important; }
/* 撤销/重做的瞬时提示：用完即从 DOM 移除，不进保存与复制的产物 */
.pm-undo-toast { position:fixed; left:50%; bottom:34px; transform:translateX(-50%); background:rgba(33,33,45,.92); color:#fff; padding:8px 16px; border-radius:8px; font-size:13px; line-height:1.4; pointer-events:none; opacity:0; transition:opacity .18s; z-index:9999; }
.pm-undo-toast.show { opacity:1; }
```

**③ JS 模块（已在无头 Chrome 对真实 PRD 结构实测 34 项全绿：全文档可编辑/排除 img 原型列/表头识别/增删行/列宽±与48px下限/行高/edited 高亮/无脏属性泄漏/幂等再init，以及文字·增行·删行·删表·列宽·行高的撤销重做、连续多步撤销、新编辑清空重做分支、恢复节点监听器仍活、输入框内交还原生撤销、toast 自动摘除。整段照贴）：**
```js
(function () {
  var EDITABLE_BLOCK_SELECTOR = 'td, th, p, li, h1, h2, h3, h4, .alert, blockquote, dd, dt';
  var EXCLUDE_SELECTOR = '.prototype-sidebar, .fab-group, .save-btn, .save-btn-container, .dual-pane-toggle, ' +
    '.col-resizer, .row-resizer, .row-ctrl, .pm-anchor, .editable-table-remove, .pm-undo-toast, script, style, iframe, button';
  var SKIP_CELL_CONTENT = 'table, iframe, video, canvas, img';   // 含这些的容器格不整体接管（如原型/截图列）
  var origMap = new WeakMap(), rowDone = new WeakSet();

  /* ========== 撤销/重做栈（纯内存，不写 DOM，不跨刷新） ========== */
  var undoStack = [], redoStack = [], MAX_STEPS = 200, applying = false;
  function pushStep(step){
    if (applying) return;                     // 撤销/重做自身产生的变更不再入栈
    undoStack.push(step);
    if (undoStack.length > MAX_STEPS) undoStack.shift();
    redoStack.length = 0;                     // 新编辑清空重做分支
  }
  function reinsert(node, parent, next){      // next 可能已被后续操作删掉，兜底 append
    if (!parent) return;
    if (next && next.parentNode === parent) parent.insertBefore(node, next); else parent.appendChild(node);
  }
  var toastEl = null, toastTimer = null;
  function toast(msg){                        // 瞬时提示：用完即从 DOM 摘除，不污染保存/复制的产物
    if (!toastEl){
      toastEl = document.createElement('div'); toastEl.className = 'pm-undo-toast';
      toastEl.setAttribute('contenteditable','false'); document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    requestAnimationFrame(function(){ if (toastEl) toastEl.classList.add('show'); });
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(function(){ if (toastEl){ toastEl.remove(); toastEl = null; } }, 1300);
  }
  function runStep(s, dir){ applying = true; try { s[dir](); } finally { applying = false; } }
  function undo(){
    commitPending();                          // 先结算正在输入的这一笔，保证栈序正确
    var s = undoStack.pop(); if (!s){ toast('没有可撤销的操作'); return; }
    runStep(s, 'undo'); redoStack.push(s); toast('已撤销');
  }
  function redo(){
    commitPending();
    var s = redoStack.pop(); if (!s){ toast('没有可重做的操作'); return; }
    runStep(s, 'redo'); undoStack.push(s); toast('已重做');
  }
  function isFormField(t){ return !!t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT'); }
  // 捕获阶段 + preventDefault：必须拦掉浏览器对 contenteditable 的原生撤销，否则两套栈会叠加执行
  document.addEventListener('keydown', function(e){
    if (!(e.metaKey || e.ctrlKey) || e.altKey) return;
    if (isFormField(e.target)) return;                                  // 输入框/下拉内交还原生行为
    var k = (e.key || '').toLowerCase();
    if (k === 'z' && !e.shiftKey){ e.preventDefault(); undo(); }        // ⌘Z / Ctrl+Z
    else if (k === 'y' || (k === 'z' && e.shiftKey)){ e.preventDefault(); redo(); }   // ⌘⇧Z / Ctrl+Y / Ctrl+⇧Z
  }, true);

  /* ---- 文字编辑：一次连续输入合并成一步（停顿 600ms / 失焦 / 触发撤销 时结算） ---- */
  var pending = null, pendTimer = null, PEND_MS = 600;
  function flagState(el){ return { changed: el.getAttribute('data-changed'), cls: el.classList.contains('edited-cell') }; }
  function applyFlag(el, s){
    if (s.changed) el.setAttribute('data-changed', s.changed); else el.removeAttribute('data-changed');
    if (s.cls) el.classList.add('edited-cell'); else el.classList.remove('edited-cell');
  }
  function syncChangedFlag(el){ if (el.innerHTML !== origMap.get(el)) markEditableCellChanged(el); }
  function reveal(el){ if (el && el.isConnected && el.scrollIntoView) el.scrollIntoView({ block:'nearest' }); }
  function seed(el){ pending = { el: el, before: el.innerHTML, flag: flagState(el) }; }
  function commitPending(){
    if (pendTimer){ clearTimeout(pendTimer); pendTimer = null; }
    var p = pending; pending = null;
    if (!p) return;
    var el = p.el, before = p.before, beforeFlag = p.flag, after = el.innerHTML;
    if (after === before) return;
    syncChangedFlag(el);
    var afterFlag = flagState(el);
    pushStep({
      undo: function(){ el.innerHTML = before; applyFlag(el, beforeFlag); reveal(el); },
      redo: function(){ el.innerHTML = after;  applyFlag(el, afterFlag);  reveal(el); }
    });
  }
  function onEditFocus(){ if (pending && pending.el !== this) commitPending(); if (!pending) seed(this); }
  function onEditInput(){
    var el = this;
    if (!pending || pending.el !== el){ commitPending(); seed(el); }
    if (pendTimer) clearTimeout(pendTimer);
    pendTimer = setTimeout(function(){
      var still = pending && pending.el;
      commitPending();
      if (still && document.activeElement === still) seed(still);       // 还在打字就续上下一步
    }, PEND_MS);
  }
  function onEditBlur(){ if (pending && pending.el === this) commitPending(); syncChangedFlag(this); }

  /* ========== 编辑接管 ========== */
  function isExcluded(el){ return !!(el.closest && el.closest(EXCLUDE_SELECTOR)); }
  function isHeaderRow(tr){ return tr.cells.length > 0 && Array.prototype.every.call(tr.cells, function(c){ return c.tagName === 'TH'; }); }
  function headerRowOf(table){
    if (table.tHead && table.tHead.rows[0]) return table.tHead.rows[0];
    for (var i=0;i<table.rows.length;i++) if (isHeaderRow(table.rows[i])) return table.rows[i];
    return table.rows[0] || null;
  }
  function markEditableCellChanged(el){ if(!el) return; el.setAttribute('data-changed','true'); el.classList.add('edited-cell'); }
  function trackEditable(el){
    if (origMap.has(el)) return; origMap.set(el, el.innerHTML);   // 内存态守卫，不写入 HTML
    el.setAttribute('contenteditable','true'); el.style.outline='none';
    el.addEventListener('focus', onEditFocus);
    el.addEventListener('input', onEditInput);
    el.addEventListener('blur', onEditBlur);
  }
  function makeDocumentEditable(root){
    (root||document).querySelectorAll(EDITABLE_BLOCK_SELECTOR).forEach(function(el){
      if (isExcluded(el)) return;
      if (el.querySelector(SKIP_CELL_CONTENT)) return;
      trackEditable(el);
    });
  }
  function wrapTable(table){
    if (table.closest('.editable-table-wrap')) return table.closest('.editable-table-wrap');
    var wrap=document.createElement('div'); wrap.className='editable-table-wrap'; wrap.setAttribute('contenteditable','false');
    table.parentNode.insertBefore(wrap, table); wrap.appendChild(table);
    var rm=document.createElement('button'); rm.type='button'; rm.className='editable-table-remove'; rm.textContent='删除表格';
    rm.addEventListener('click', function(e){
      e.preventDefault();
      var parent=wrap.parentNode, next=wrap.nextSibling;
      wrap.remove();                                          // 节点留在栈里，监听器不丢，撤销即原样插回
      pushStep({ undo:function(){ reinsert(wrap, parent, next); reveal(wrap); }, redo:function(){ wrap.remove(); } });
    });
    wrap.appendChild(rm); return wrap;
  }
  function blankRowFrom(tr){
    var clone=tr.cloneNode(true); clone.style.height=''; clone.removeAttribute('id');
    Array.prototype.forEach.call(clone.cells, function(c){
      c.removeAttribute('rowspan'); c.removeAttribute('colspan'); c.removeAttribute('id');
      c.removeAttribute('data-changed'); c.classList.remove('edited-cell');
      c.querySelectorAll('.row-ctrl, .col-resizer, .row-resizer, .pm-anchor').forEach(function(n){
        if(n.classList.contains('pm-anchor')){ while(n.firstChild) n.parentNode.insertBefore(n.firstChild,n); n.remove(); } else n.remove();
      });
      if(!c.querySelector('iframe, img, video, canvas')) c.innerHTML='<br>';
      c.removeAttribute('contenteditable');
    });
    return clone;
  }
  function installRowControls(tr){
    var first=tr.cells[0]; if(!first || first.querySelector(':scope > .pm-anchor > .row-ctrl')) return;
    first.style.position='relative';
    var anchor=document.createElement('span'); anchor.className='pm-anchor'; anchor.setAttribute('contenteditable','false');
    var ctrl=document.createElement('span'); ctrl.className='row-ctrl';
    var add=document.createElement('button'); add.type='button'; add.className='row-add'; add.textContent='+'; add.title='在下方插入一行';
    var del=document.createElement('button'); del.type='button'; del.className='row-del'; del.textContent='−'; del.title='删除本行';
    add.addEventListener('click', function(e){
      e.preventDefault();
      var nr=blankRowFrom(tr), parent=tr.parentNode, next=tr.nextSibling;
      parent.insertBefore(nr, next); decorateRow(nr); makeDocumentEditable(nr);
      pushStep({
        undo:function(){ nr.remove(); },
        redo:function(){ if(tr.parentNode) tr.parentNode.insertBefore(nr, tr.nextSibling); else reinsert(nr, parent, next); reveal(nr); }
      });
    });
    del.addEventListener('click', function(e){
      e.preventDefault();
      var body=tr.parentNode; var dataRows=Array.prototype.filter.call(body.rows, function(r){return !isHeaderRow(r);});
      if(dataRows.length<=1) return;
      var next=tr.nextSibling;
      tr.remove();                                            // 同上：整行节点保活在栈里，撤销后控件仍可用
      pushStep({ undo:function(){ reinsert(tr, body, next); reveal(tr); }, redo:function(){ tr.remove(); } });
    });
    ctrl.appendChild(add); ctrl.appendChild(del); anchor.appendChild(ctrl); first.insertBefore(anchor, first.firstChild);
  }
  function ensureCols(table){
    if (table.querySelector('colgroup')) return table.querySelector('colgroup');
    var headRow=headerRowOf(table); if(!headRow) return null;
    var cg=document.createElement('colgroup');
    for(var i=0;i<headRow.cells.length;i++){ var col=document.createElement('col'); col.style.width=headRow.cells[i].offsetWidth+'px'; cg.appendChild(col); }
    table.insertBefore(cg, table.firstChild); return cg;
  }
  function installColResizers(table){
    var cg=ensureCols(table); if(!cg) return; var cols=cg.querySelectorAll('col');
    var headRow=headerRowOf(table); if(!headRow) return;
    Array.prototype.forEach.call(headRow.cells, function(th, idx){
      if(idx>=cols.length) return; if(th.querySelector(':scope > .col-resizer')) return;
      th.style.position='relative';
      var h=document.createElement('span'); h.className='col-resizer'; h.setAttribute('contenteditable','false');
      var col=cols[idx];
      h.addEventListener('mousedown', function(e){
        e.preventDefault(); e.stopPropagation();
        var startX=e.clientX, startW=col.offsetWidth||th.offsetWidth, beforeW=col.style.width;
        h.classList.add('active'); document.body.classList.add('col-resizing');
        function mv(ev){ col.style.width=Math.max(48, startW+(ev.clientX-startX))+'px'; }
        function up(){
          document.removeEventListener('mousemove',mv); document.removeEventListener('mouseup',up);
          h.classList.remove('active'); document.body.classList.remove('col-resizing');
          var afterW=col.style.width;
          if(afterW!==beforeW) pushStep({ undo:function(){ col.style.width=beforeW; }, redo:function(){ col.style.width=afterW; } });
        }
        document.addEventListener('mousemove',mv); document.addEventListener('mouseup',up);
      });
      th.appendChild(h);
    });
  }
  function installRowResizer(tr){
    var first=tr.cells[0]; if(!first || first.querySelector(':scope > .row-resizer')) return;
    first.style.position='relative';
    var h=document.createElement('span'); h.className='row-resizer'; h.setAttribute('contenteditable','false');
    h.addEventListener('mousedown', function(e){
      e.preventDefault(); e.stopPropagation();
      var startY=e.clientY, startH=tr.offsetHeight, beforeH=tr.style.height;
      h.classList.add('active'); document.body.classList.add('row-resizing');
      function mv(ev){ tr.style.height=Math.max(24, startH+(ev.clientY-startY))+'px'; }
      function up(){
        document.removeEventListener('mousemove',mv); document.removeEventListener('mouseup',up);
        h.classList.remove('active'); document.body.classList.remove('row-resizing');
        var afterH=tr.style.height;
        if(afterH!==beforeH) pushStep({ undo:function(){ tr.style.height=beforeH; }, redo:function(){ tr.style.height=afterH; } });
      }
      document.addEventListener('mousemove',mv); document.addEventListener('mouseup',up);
    });
    first.appendChild(h);
  }
  function decorateRow(tr){ if(rowDone.has(tr) || isHeaderRow(tr) || tr.closest('thead')) return; rowDone.add(tr); installRowControls(tr); installRowResizer(tr); }
  function installTableControls(root){
    (root||document).querySelectorAll('table').forEach(function(table){
      if(isExcluded(table) || table.closest('.no-edit')) return;
      if(table.closest('td.desc') || table.classList.contains('element-table')) return;  // 功能节内嵌的元素表不冻结列宽、不挂行列手柄
      wrapTable(table); installColResizers(table);
      Array.prototype.forEach.call(table.rows, decorateRow);
    });
  }
  function init(root){ installTableControls(root); makeDocumentEditable(root); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', function(){ init(document); }); else init(document);
  window.PMEdit={ init:init, makeDocumentEditable:makeDocumentEditable, installTableControls:installTableControls,
                  undo:undo, redo:redo, canUndo:function(){ return undoStack.length>0; }, canRedo:function(){ return redoStack.length>0; } };
})();
```

**④ 接入约定：**
- 所有定宽表（含页面元素表）必须带 `<colgroup><col>`（见 §2.5），列宽拖拽改的就是这些 `<col>`。
- 某张表确实不想被编辑/加控件时，给该 `<table>` 加 `class="no-edit"` 豁免（如纯展示装饰表）。
- **迭代联动（接 §5.3）：** 新增表格/新增整块正文后，调用 `PMEdit.init(新节点)` 让控件对新节点幂等生效；`PMEdit.init`、`installTableControls`、`makeDocumentEditable` 均可重复安全调用，不会重复加手柄。
- 保存仍走 §2.4 的「💾 保存并通知AI」按钮抓 `outerHTML`；编辑内容、`edited-cell`、inline 列宽/行高都会一并落盘。

**⑤ 撤销 / 重做（必做 · 快捷键）**

> **背景（踩坑记录）：** 删掉一行或整张表后**没有任何退路**——只能重新打开文件丢掉所有未保存的修改。浏览器对 `contenteditable` 的原生撤销只覆盖文字，管不了增删行、删表和尺寸拖拽，且和自定义逻辑会打架。**故在编辑模块里内建统一撤销栈。**

- **快捷键（Mac / Windows 都支持）：**

  | 操作 | Mac | Windows / Linux |
  |------|-----|-----------------|
  | 撤销 | `⌘ + Z` | `Ctrl + Z` |
  | 重做 | `⌘ + Shift + Z` | `Ctrl + Y`（同时兼容 `Ctrl + Shift + Z`） |

- **覆盖范围（四类操作进同一个栈，按操作发生顺序连续撤销）：**
  1. **文字编辑** —— 一次连续输入合并成一步（停顿 600ms、失焦、或按下撤销键时结算），不会一个字一步。
  2. **表格增删行** —— `＋` 插入行、`－` 删除行。
  3. **删除表格** —— 整张表连同 `.editable-table-wrap` 一起恢复。
  4. **尺寸调整** —— 列宽（`col.style.width`）、行高（`tr.style.height`），一次拖拽一步（`mouseup` 才入栈，拖动过程不刷屏）。
- **新编辑清空重做分支**：撤销若干步后又动手改了内容，重做栈立即清空——与所有编辑器一致的行为，避免出现分叉历史。
- **关键实现点（别踩）：**
  - **删除必须"保活节点"，不能存 HTML 字符串。** 删行/删表时把 `tr` / `wrap` 的**节点对象**连同 `parentNode` + `nextSibling` 存进栈，撤销时原样 `insertBefore` 回去——这样行控件、拖拽手柄、`contenteditable` 监听全都还在。若改成存 `innerHTML` 再回填，恢复出来的是**死节点**：按钮还在但点不动，还得重跑一遍 `PMEdit.init`。
  - **`nextSibling` 可能已被后续操作删掉**，回插前判断 `next.parentNode === parent`，否则退化成 `appendChild`。
  - **必须在捕获阶段 `preventDefault` 拦掉原生撤销**，否则浏览器的 contenteditable undo 和本栈会**同时执行、撤两步**。`INPUT/TEXTAREA/SELECT` 内则放行交还原生行为。
  - **撤销/重做期间设 `applying` 标志位屏蔽入栈**，否则恢复动作自己会被记成新的一步，形成死循环。
  - **撤销前先结算正在输入的那一笔**（`commitPending()`），否则"打字 → 立刻 ⌘Z"会先撤掉更早的操作、把刚打的字留在页面上。
  - **文字步要连 `data-changed` / `.edited-cell` 一起存取**，否则撤回到原始内容后绿色高亮还赖着不走。
  - 栈上限 200 步（删表节点常驻内存，不设上限会越用越沉）。
- **不做的事（如实说明，别向用户过度承诺）：**
  - **不承诺跨刷新保留撤销历史**——栈只在内存里，刷新 / 重新打开文件即清空。要留档就先保存。
  - 撤销栈**不写进 DOM**（遵守本节「不落 `data-*` 痕迹」的约定），保存与 §2.8 复制的产物保持干净。
  - 提示用的 `.pm-undo-toast` **显示完即从 DOM 移除**，所以 §2.4 保存和 §2.8 复制的逻辑**都不需要改**——不用把它加进任何排除名单。
- **入口：只做快捷键，不加常驻按钮。** 若后续要加可见入口，放进「更多」菜单，不要再往悬浮区塞按钮（左下角一键复制、右下角双栏预览+保存的布局不动）。程序化调用走 `PMEdit.undo()` / `PMEdit.redo()`，状态查询走 `PMEdit.canUndo()` / `PMEdit.canRedo()`。

### 2.8 左下角「一键复制全文」（必做 · 原型 iframe 自动转图片）

> **目的：** 方便把整份 PRD 一键拷到钉钉/Word 等外部文档。复制必须是**富文本**（`text/html`，保留表格/标题/加粗/列表），并在导出前**剥离所有交互骨架与编辑痕迹**，否则粘出去会带一堆手柄、绿色高亮和 `contenteditable` 脏属性。**飞书并排交付走 §2.10，不使用本节的扁平表粘贴路径。**
>
> **踩坑记录（v2.6 修正）：** 旧版直接 `iframe.remove()`，PRD 粘出去后**原型/流程图全部消失**，PM 每次都要手动重新截图再贴一遍。现固化为：复制前先把每个 iframe 通过本地导出服务换成 **base64 内联图片**，一次粘贴即完整。

**① 按钮：** 页面**左下角**固定一个 `.copy-all-fab`（`position:fixed; left:28px; bottom:28px`），`onclick="copyAllContent()"`，文案「📋 一键复制全文」。与右下角 `.fab-group`（双栏/保存）分居两侧；双栏打开时右侧面板不影响左下角，无需偏移。另配一个 `.copy-toast`（左下、`bottom:80px`）做轻量结果反馈，默认 `opacity:0`、`.show` 时淡入，2 秒后自动隐藏。**取图期间 toast 常驻**（「正在生成原型图片 n/N…」），出结果后才进入 2 秒自动隐藏。

**② 两类图都要内联成 base64（本节核心）：**

PRD 里的图有两种来源，**都得处理**，只处理 iframe 是不够的：

| 来源 | 形态 | 接口 |
|---|---|---|
| 活原型 / 流程图 | `<iframe src="../原型/x.html#p1">` | `POST /api/snapshot` → Playwright 渲染出 PNG |
| 详细方案【界面原型】的截图 | `<img src="../原型截图/x.png">` | `POST /api/asset` → 直接读本地文件转 base64 |

- **必须走本地导出服务**，理由与 §4.5 同源：`file://` 下浏览器既不能 `fetch` 本地 PNG、canvas 也会被跨源污染，**base64 只能由服务端下发**。禁止为此新造 `html2canvas` / `html-to-image` 前端截图路径。
- PRD 底部引入 `<script src="../../scripts/prototype-export-client.js?v=YYYYMMDD-prd"></script>`（PRD 在 `[需求名]/需求文档/` 下，故是 `../../scripts/`），拿到 `window.snapshotPrototypeViaServer(src,{base})` 与 `window.inlineAssetViaServer(src,{base})`。
- `/api/snapshot` 入参 `{src, base, scale?}` → 回 `{ok, dataUrl, cached, bytes}`。**取图策略＝缓存优先 + 自动重渲**：截图存在且比原型 HTML 新 → 直接复用 `[需求名]/原型截图/`（或 `流程图截图/`）里已有的 PNG；否则实时用 Playwright 只渲这一页再落盘。`scale` 默认 `2`（与整轮导出一致，保证同一份文档里图片清晰度统一），体积敏感时可传 `1`。
- **服务端会自动适配四种 iframe**（不用 PRD 侧操心）：平铺原型的 `.device[id]`（按 hash 定位）、流程图的 `.chart-container`、单屏页（`.screen`/`.device`/`main`）、带 query 的片段（如 `?only=flow-main`，query 会原样带上并单独缓存）。
- `/api/asset` 只放行 `png/jpg/jpeg/gif/webp/svg` 且必须落在项目目录内、单张 ≤12MB —— 它把文件原样吐成 base64，不能退化成任意文件读取。
- **按 `src` 去重 + 页面内 `Map` 缓存**：同一份 PRD 里同一个 src 只取一次；同一次会话第二次复制直接秒出。

**③ 三步走：剥骨架 → 取图 → 落图（顺序不能反）**

1. **`stripSkeleton()`**：`document.body.cloneNode(true)` 后删掉 `.prototype-sidebar`、`.fab-group`、`.copy-all-fab`、`.copy-toast`、`.col-resizer`、`.row-resizer`、`.row-ctrl`、`.pm-anchor`、`.editable-table-remove`、`script`/`noscript`；`.editable-table-wrap` 用其内部 `<table>` 替换自身。**iframe/img 此时先留着。**
2. **`collectMedia(clone)`**：**只扫 clone 里活下来的节点**去取图。
   > **踩坑（必须照做）：** 早期版本按 `document` 扫 iframe，把 §2.6 右侧双栏预览的 `#prototypeFrame` 也算了进去——它随 `.prototype-sidebar` 一起被删了，结果**白渲一张图、toast 还多报一张**（说"3 张"实际只贴出 2 张）。按 clone 扫天然规避。
   > **踩坑 2（同样必须照做）：** 页面 CSS 全在 `<head>` 里，`document.body.cloneNode(true)` **带不走**，`.proto-shot` 那类尺寸约束会整个丢失，1200px 的截图直接把正文撑爆、功能节被挤成"一行一个字"。所以 `stripSkeleton()` 要**趁 clone 与实时 DOM 还一一对应**（删节点之前，两边 `querySelectorAll('img')` 索引一致），把每张图的实际显示宽度 `getBoundingClientRect().width` 固化成内联 `width` + `max-width:100%`。
3. **`finalizeClone(clone, jobs, splitWidths)`**：进来先 `mergeSplitTables(clone, splitWidths)` 把 `table.pe-split` 合并成一张扁平表（见下条；合表只是搬节点，jobs 里的元素引用仍然有效），再把 iframe 换成 `<img src="data:image/png;base64,…">`（失败的才删）、本地 `<img>` 的 `src` 换成 dataUrl（失败的保留原样）；再移除 `contenteditable`、`data-changed`/`data-original`/`data-orig`/`data-pm-tracked` 与 `.edited-cell`；给 `table` 补 `border-collapse/width`、`th,td` 补 `1px` 边框+内边距、`th` 补浅底色（内联 style，确保粘到无样式环境也有框）；最后把 `img` 的 `src` 绝对化——**`data:` 开头的要跳过**，否则会把 base64 改坏。
   > **粘出去必须只有一层表格，同时保住并排版式（v2.4 飞书实测修正）：** `table.pe-split` 本质是「表格里再套元素表」，飞书/钉钉粘贴时会把嵌套结构抽平——**原型图丢失、元素表所有单元格挤成一段没有换行的文字**（v2.2 翻车）。v2.3 改成上下两块虽然能粘，但**丢掉了原型 1/3、元素表 2/3 的并排版式**。v2.4 的做法是把并排块合并成一张 6 列扁平表：第 1 行 `<th>界面原型</th><th colspan="5">页面元素</th>`；第 2 行第 1 格是 `<td rowspan="元素行数+1">`，放原型图（`width:100%`，随列宽缩放），其后 5 个 `<th>` 承接元素表表头；元素表正文行依次克隆进来。列宽：左列固定 `33.33%`，右侧 5 列按元素表在页面上的**实测宽度比例**换算——`measureSplitTables()` 在克隆前从实时 DOM 读 `getBoundingClientRect().width`，合表时写成 `<colgroup>` 百分比。没有元素表可合并时退回上下堆叠。**原型链接只保留在项目信息表，不在功能页图片下方或复制产物中重复输出**。**页面内的并排展示不受影响**，只在复制时合表；流程图的图（`.flow-frame` / `.fn-flow` 里的 iframe）保持正文全宽。

**④ 三档降级（必须据实告知，不许静默失败）：**

| 情况 | 行为 | toast 文案 |
|---|---|---|
| 全部取图成功 | iframe 换成图、本地 img 内联 | `已复制全文（含 N 张图），可粘贴到钉钉/Word；飞书请点「同步到飞书」` |
| 部分失败 | 失败的 iframe 删掉、失败的 img 保留原样 | `已复制全文，含 N 张图，M 张生成失败已跳过` |
| 服务整体不可用 | 退回旧行为（删所有 iframe、img 留本地路径） | `导出服务未启动，已按纯文本复制（原型图缺失）` |

**⑤ 体积控制（不做会直接失败）：** 服务下发的是 `scale=2` 的交付级 PNG，单张能到 3MB —— 一份含 3 个 iframe + 8 张原型截图的真实 PRD 实测**原始合计约 19.5MB**，转 base64 后 26MB，远超各家文档粘贴能吃下的量。故取到 dataUrl 后**在 PRD 页面本地降采样**：宽度上限 `MAX_IMG_WIDTH = 2000`，超出的按比例缩到 2000px 宽再以 `image/jpeg`（质量 0.9）重编码，先铺白底再画（JPEG 无透明通道）。
- **为什么可以在前端做**：`data:` URL 属同源，**不会污染 canvas**——被 `file://` 封死的只有"读本地文件"，不是"处理已经拿到手的 base64"。所以服务只负责突破 `file://` 的读取限制，缩放留在浏览器，无需任何图像库。
- 缩放失败（`onerror`/`toDataURL` 抛错）**一律退回原图**，绝不因为压缩失败就丢图。
- **粘出去「发虚」是降采样造成的，不是 JPEG 造成的（v2.8 实测，别改错地方）：** 上限曾定在 1200 + 质量 0.85，PM 反馈粘进文档发虚。同一素材同一区域四档对照 —— JPEG .85 / JPEG .95 / PNG 无损 / WebP .92，**都缩到 1200 后几乎无差别**，而不降采样的原图明显锐利。细节是在缩放那一步丢的，换编码格式救不回来，唯一有效的是抬高 `MAX_IMG_WIDTH`。9 张素材实测合计：`1200/.85 = 0.90MB`、`1600/.9 = 1.65MB`、`2000/.9 = 2.20MB`、`2880 原尺寸/.9 = 3.60MB`；取 **2000** 是清晰度与体积的拐点。
- **别用「贴出来看着还行」判断够不够。** 图在文档里的显示宽度由 ④ 固化的表格列宽决定（实测 335px），**这个尺寸下 1200 和 2880 肉眼无差别**，差异只在读者放大看细节时暴露。验收要放大到 1000px 以上再看。
- 再要更清晰只能继续调大 `MAX_IMG_WIDTH`，代价是体积近似平方级上升；**WebP 体积更优（`2000/.9` 仅 1.34MB）但钉钉/飞书/Word 对剪贴板内 base64 WebP 的支持未实测，不要默认切过去**。

**⑥ 写剪贴板：** 优先 `navigator.clipboard.write([new ClipboardItem({'text/html':blobHtml,'text/plain':blobText})])`（`text/plain` = 清洗后 `clone.innerText` 兜底）；不支持或被拒时**回退**到离屏 `contenteditable` 容器 + 选区 + `document.execCommand('copy')`。成功/失败都用 `.copy-toast` 提示。

**⑦ JS（整段照贴到 PRD 底部，须在 `prototype-export-client.js` 之后）：**
```js
(function(){
  var mediaCache = new Map();   // src → dataUrl，同一次会话复用（iframe 与 img 共用）
  var MAX_IMG_WIDTH = 2000;     // 粘出去的图片宽度上限，见 ⑤ 体积控制（1200 会让放大看时发虚）

  // 服务下发的是 2 倍图（一张能到 3MB），直接塞剪贴板会几十 MB。
  // data: URL 不会污染 canvas，所以缩放可以在本页做完，不用再依赖任何图像库。
  function shrinkDataUrl(dataUrl, maxWidth){
    return new Promise(function(resolve){
      var im = new Image();
      im.onload = function(){
        if(!im.naturalWidth || im.naturalWidth <= maxWidth){ resolve(dataUrl); return; }
        try{
          var r = maxWidth / im.naturalWidth;
          var c = document.createElement('canvas');
          c.width = Math.round(im.naturalWidth * r);
          c.height = Math.round(im.naturalHeight * r);
          var ctx = c.getContext('2d');
          ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, c.width, c.height);  // JPEG 没有透明通道，先铺白底
          ctx.drawImage(im, 0, 0, c.width, c.height);
          resolve(c.toDataURL('image/jpeg', 0.9));
        }catch(e){ resolve(dataUrl); }   // 缩放失败就用原图，不能因此丢图
      };
      im.onerror = function(){ resolve(dataUrl); };
      im.src = dataUrl;
    });
  }

  // ① 先剥交互骨架，iframe/img 都先留着
  function stripSkeleton(){
    var clone = document.body.cloneNode(true);
    // 页面 CSS 在 <head> 里，克隆 body 带不走 → 原型截图会按 1200px 原图把正文撑爆、
    // 功能节被挤成一行一个字。趁 clone 与实时 DOM 还一一对应，把实际显示宽度固化成内联样式。
    var live = document.body.querySelectorAll('img'), copies = clone.querySelectorAll('img');
    for(var i=0; i<live.length && i<copies.length; i++){
      var w = Math.round(live[i].getBoundingClientRect().width);
      if(w > 0){ copies[i].style.width = w + 'px'; copies[i].style.height = 'auto'; }
      copies[i].style.maxWidth = '100%';
    }
    clone.querySelectorAll('.prototype-sidebar, .fab-group, .copy-all-fab, .copy-toast, .col-resizer, .row-resizer, .row-ctrl, .pm-anchor, .editable-table-remove, script, noscript').forEach(function(n){ n.remove(); });
    clone.querySelectorAll('.editable-table-wrap').forEach(function(w){ var t=w.querySelector('table'); if(t) w.replaceWith(t); else w.remove(); });
    return clone;
  }

  // ② 只扫 clone 里活下来的节点，逐个取 base64
  async function collectMedia(clone){
    var jobs = [];
    clone.querySelectorAll('iframe[src]').forEach(function(el){
      jobs.push({ el: el, src: el.getAttribute('src'), kind: 'frame' });
    });
    clone.querySelectorAll('img[src]').forEach(function(el){
      var s = el.getAttribute('src');
      if(s && !/^data:/i.test(s)) jobs.push({ el: el, src: s, kind: 'asset' });
    });

    var out = { ok:0, fail:0, serviceDown:false, jobs: jobs };
    if(!jobs.length) return out;
    if(typeof window.snapshotPrototypeViaServer !== 'function' || typeof window.inlineAssetViaServer !== 'function'){
      out.serviceDown = true; out.fail = jobs.length; return out;
    }

    var srcs = [];
    jobs.forEach(function(j){ if(srcs.indexOf(j.src) === -1) srcs.push(j.src); });

    // 先把"服务在不在"一次性问清楚，再逐张取图。
    // 别靠嗅探第一张的报错文案来判断服务死活——那既不准，又会让每张图都白等一遍探测。
    // 这一步最慢：健康探测 8s + 唤起 launcher + 等浏览器冷启动最多 30s，实测服务确实没起时约 39s，
    // 所以必须挂常驻 toast 说明在等什么，不能让用户对着不动的界面猜。
    if(mediaCache.size < srcs.length){
      showToast('正在唤起原型导出服务（首次启动较慢，最长约 40 秒）…', false, true);
      try{
        await window.ensureExportServerReady();
      }catch(e){
        console.warn('[copy-all] 导出服务不可用', e);
        out.serviceDown = true; out.fail = srcs.length; return out;
      }
    }

    for(var i=0;i<srcs.length;i++){
      var src = srcs[i];
      if(mediaCache.has(src)){ out.ok++; continue; }
      showToast('正在生成图片 '+(i+1)+'/'+srcs.length+'…', false, true);
      var kind = jobs.filter(function(j){ return j.src === src; })[0].kind;
      try{
        var data = kind === 'frame'
          ? await window.snapshotPrototypeViaServer(src, {})
          : await window.inlineAssetViaServer(src, {});
        mediaCache.set(src, await shrinkDataUrl(data.dataUrl, MAX_IMG_WIDTH)); out.ok++;
      }catch(e){
        console.warn('[copy-all] 取图失败', src, e);
        out.fail++;   // 单张失败不影响其余，最后由 toast 如实报数
      }
    }
    return out;
  }

  // ③ 落图 + 清编辑痕迹 + 补排版
  // 通用复制（钉钉/Word）把并排块合并成一张无嵌套扁平表：第一列 33.33% 用 rowspan 承载原型图，
  // 其余 5 列是元素表。飞书会丢弃单元格内图片，不能用此路径做并排交付，必须走 §2.10 OpenAPI。
  function measureSplitTables(){
    return Array.prototype.map.call(document.querySelectorAll('table.pe-split'), function(t){
      var et = t.querySelector('table.element-table');
      var row = et && et.querySelector('tbody tr');
      if(!row) return [];
      return Array.prototype.map.call(row.children, function(c){ return c.getBoundingClientRect().width; });
    });
  }

  function mergeSplitTables(clone, allWidths){
    var idx = -1;
    Array.prototype.slice.call(clone.querySelectorAll('table.pe-split')).forEach(function(t){
      idx++;
      var cells = t.querySelectorAll(':scope > tbody > tr > td');
      var tdLeft = cells[0], tdRight = cells[1];
      var et = tdRight ? tdRight.querySelector('table.element-table') : null;
      if(!et){
        // 没有元素表可合并时退回上下堆叠，至少保住内容
        var frag = document.createDocumentFragment();
        Array.prototype.forEach.call(cells, function(td){
          while(td.firstChild){ frag.appendChild(td.firstChild); }
        });
        t.replaceWith(frag); return;
      }

      var headRow = et.querySelector('thead tr');
      var heads = headRow ? Array.prototype.slice.call(headRow.children).map(function(c){ return c.textContent.trim(); }) : [];
      var bodyRows = Array.prototype.slice.call(et.querySelectorAll(':scope > tbody > tr'));
      if(!heads.length && bodyRows[0]){
        Array.prototype.forEach.call(bodyRows[0].children, function(){ heads.push(''); });
      }
      var n = heads.length;

      var widths = allWidths[idx] || [];
      var sum = widths.reduce(function(a,b){ return a + b; }, 0);
      if(!widths.length || !sum){ widths = []; for(var k=0;k<n;k++) widths.push(1); sum = n || 1; }

      var merged = document.createElement('table');
      merged.className = 'pe-merged';
      var cg = document.createElement('colgroup');
      var c0 = document.createElement('col'); c0.style.width = '33.33%'; cg.appendChild(c0);
      widths.forEach(function(w){
        var col = document.createElement('col');
        col.style.width = (Math.round(w / sum * 6667) / 100) + '%';
        cg.appendChild(col);
      });
      merged.appendChild(cg);

      var tb = document.createElement('tbody');
      var r1 = document.createElement('tr');
      var h0 = document.createElement('th'); h0.textContent = '界面原型'; r1.appendChild(h0);
      var h1 = document.createElement('th'); h1.textContent = '页面元素'; h1.colSpan = n; r1.appendChild(h1);
      tb.appendChild(r1);

      var r2 = document.createElement('tr');
      var protoCell = document.createElement('td');
      protoCell.className = 'proto-cell';
      protoCell.rowSpan = bodyRows.length + 1;
      if(tdLeft){
        var frameEl = tdLeft.querySelector('.prototype-frame');
        Array.prototype.forEach.call((frameEl || tdLeft).querySelectorAll('iframe'), function(f){
          protoCell.appendChild(f);
        });
      }
      r2.appendChild(protoCell);
      heads.forEach(function(txt){ var th = document.createElement('th'); th.textContent = txt; r2.appendChild(th); });
      tb.appendChild(r2);

      bodyRows.forEach(function(tr){
        var nr = document.createElement('tr');
        Array.prototype.forEach.call(tr.children, function(c){ nr.appendChild(c.cloneNode(true)); });
        tb.appendChild(nr);
      });
      merged.appendChild(tb);
      t.replaceWith(merged);
    });
  }

  function finalizeClone(clone, jobs, splitWidths){
    mergeSplitTables(clone, splitWidths || []);
    (jobs||[]).forEach(function(j){
      var url = mediaCache.get(j.src);
      if(j.kind === 'frame'){
        if(!url){ j.el.remove(); return; }              // 原型取图失败 → 退回删除
        var img = document.createElement('img');
        img.src = url;
        img.alt = j.el.getAttribute('title') || '原型预览';
        var merged = j.el.closest('table.pe-merged');
        var box = j.el.closest('.prototype-frame');
        var isProto = j.el.classList.contains('prototype-iframe') || !!box;
        var pw = box ? (parseInt(box.getAttribute('data-pw'), 10) || 375) : 375;
        img.style.cssText = merged
          ? 'width:100%;max-width:100%;height:auto;border:1px solid #e5e3f5;border-radius:8px;'
          : (isProto
            ? 'width:' + Math.round(pw) + 'px;max-width:100%;height:auto;border:1px solid #e5e3f5;border-radius:8px;'
            : 'max-width:100%;height:auto;border:1px solid #e5e3f5;border-radius:8px;');
        if(isProto && !merged) img.setAttribute('width', String(Math.round(pw)));
        j.el.replaceWith(img);
      } else if(url){
        j.el.setAttribute('src', url);                  // 截图内联失败 → 保留原样，由 toast 如实报数
      }
    });
    // 原型 iframe 已换成图片，外层缩放容器不再需要——留着会在粘贴目标里变成一条定高灰带
    clone.querySelectorAll('.prototype-frame').forEach(function(box){
      while(box.firstChild){ box.parentNode.insertBefore(box.firstChild, box); }
      box.remove();
    });
    clone.querySelectorAll('[contenteditable]').forEach(function(el){ el.removeAttribute('contenteditable'); });
    ['data-changed','data-original','data-orig','data-pm-tracked'].forEach(function(a){ clone.querySelectorAll('['+a+']').forEach(function(el){ el.removeAttribute(a); }); });
    clone.querySelectorAll('.edited-cell').forEach(function(el){ el.classList.remove('edited-cell'); });
    clone.querySelectorAll('table').forEach(function(t){ t.style.borderCollapse='collapse'; t.style.width='100%'; });
    clone.querySelectorAll('table.pe-merged').forEach(function(t){ t.style.tableLayout='fixed'; });
    clone.querySelectorAll('table th, table td').forEach(function(c){ c.style.border='1px solid #ccc'; c.style.padding='6px 10px'; c.style.verticalAlign='top'; });
    clone.querySelectorAll('table th').forEach(function(c){ if(!c.style.background) c.style.background='#f2f1f8'; });
    clone.querySelectorAll('img').forEach(function(img){
      try{ if(!/^data:/i.test(img.getAttribute('src')||'')) img.setAttribute('src', img.src); }catch(e){}
    });
    return clone;
  }

  function showToast(msg, err, sticky){
    var t=document.querySelector('.copy-toast');
    if(!t){ t=document.createElement('div'); t.className='copy-toast'; document.body.appendChild(t); }
    t.textContent=msg; t.style.background= err? '#c0392b' : '#2a2459'; t.classList.add('show');
    clearTimeout(showToast._t);
    if(!sticky) showToast._t=setTimeout(function(){ t.classList.remove('show'); }, 2600);
  }

  async function writeClipboard(html, text){
    try{
      if(navigator.clipboard && window.ClipboardItem){
        await navigator.clipboard.write([new ClipboardItem({
          'text/html': new Blob([html],{type:'text/html'}),
          'text/plain': new Blob([text],{type:'text/plain'})
        })]);
        return true;
      }
      throw new Error('no async clipboard');
    }catch(e){
      var holder=document.createElement('div'); holder.setAttribute('contenteditable','true');
      holder.style.cssText='position:fixed;left:-99999px;top:0;opacity:0;'; holder.innerHTML=html;
      document.body.appendChild(holder);
      var range=document.createRange(); range.selectNodeContents(holder);
      var sel=window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
      var okc=document.execCommand('copy'); sel.removeAllRanges(); holder.remove();
      if(!okc) throw new Error('execCommand 拒绝');
      return true;
    }
  }

  async function copyAllContent(){
    try{
      var splitWidths = measureSplitTables();
      var clone = stripSkeleton();
      var media = await collectMedia(clone);
      finalizeClone(clone, media.jobs, splitWidths);
      await writeClipboard('<meta charset="utf-8">'+clone.innerHTML, clone.innerText);
      if(media.serviceDown)     showToast('导出服务未启动，已按纯文本复制（原型图缺失）', true);
      else if(media.fail)       showToast('已复制全文，含 '+media.ok+' 张图，'+media.fail+' 张生成失败已跳过', true);
      else if(media.ok)         showToast('已复制全文（含 '+media.ok+' 张图），可粘贴到钉钉/Word；飞书请点「同步到飞书」');
      else                      showToast('已复制全文，可粘贴到钉钉/Word；飞书请点「同步到飞书」');
    }catch(e){
      showToast('复制失败，请手动全选复制：'+(e.message||e), true);
    }
  }
  window.copyAllContent=copyAllContent;
})();
```

**⑧ CSS 草图：**
```css
.copy-all-fab { position:fixed; left:28px; bottom:28px; z-index:1001; background:#fff; color:#3b357a; border:1px solid #d8d4f0; border-radius:12px; padding:13px 20px; font-size:14px; font-weight:700; cursor:pointer; box-shadow:0 4px 16px rgba(91,91,214,.18); display:flex; align-items:center; gap:8px; }
.copy-all-fab:hover { transform:translateY(-2px); border-color:#5b5bd6; }
.copy-toast { position:fixed; left:28px; bottom:80px; z-index:1002; max-width:360px; background:#2a2459; color:#fff; padding:11px 16px; border-radius:10px; font-size:13px; box-shadow:0 8px 24px rgba(20,16,70,.28); opacity:0; transform:translateY(8px); pointer-events:none; transition:opacity .2s, transform .2s; }
.copy-toast.show { opacity:1; transform:translateY(0); }
```

> **取材限制（据实说明，勿夸大）：**
> - base64 内联图**不依赖本地路径**，这正是必须走服务出 base64、而不是贴相对路径 `<img>` 的原因。
> - 但**目标文档是否真的会把 base64 图存下来，取决于它自己的粘贴实现**——钉钉/飞书/Word 各不相同，首次接入某个目标文档时**必须人工粘一次确认**，不要向用户承诺"一定能带图"。
> - **耗时实测**（某复杂 PRD，2 个 iframe + 8 张原型截图）：截图已存在时**全程 0.7 秒**（10 张全部命中缓存）；服务没起、需要唤起并冷启动 Chromium 时最长约 **40 秒**；确认服务起不来时也是这个量级才出降级提示，所以那句常驻 toast 不能省。
> - 复制出的富文本约 **3.8MB**（10 张图解码后 2.83MB，base64 文本再膨胀 1.33×；原始素材 19.5MB，经 ⑤ 降采样）。**报体积给用户时要报剪贴板里的 base64 量，不是解码后的字节数**——两者差 1/3，按后者承诺会低估。

---

### 2.9 内网（http · 不安全上下文）下的真实边界（必须如实告知用户，不许含糊）

PRD HTML 会被推到公司内网供多人浏览。内网是 `http://` 非 localhost，属**不安全上下文**——`navigator.clipboard`、`ClipboardItem`、`showSaveFilePicker` 一律不存在。不要按"我本机点着好使"就当功能可用。

| 能力 | 作者本机（`file://`） | 内网访客（`http://` 非 localhost） |
|---|---|---|
| `💾 保存并通知AI` | ✅ 覆写本地文件 | ⚠️ 无 File System Access → 降级为**下载一份副本** |
| `📋 一键复制全文` | ✅ | ✅ 但 `navigator.clipboard` 在不安全上下文不存在，**必须有 `execCommand` 兜底**否则整个复制哑火 |
| 原型取图（`/api/snapshot`、`/api/asset`） | ✅ | ✅ 但服务端要按项目目录相对解析发起页，见下面这条踩坑 |

> **踩坑（v2.7 修正）：** 内网用 http 打开时 `location.pathname` 是**站点根路径**、磁盘上并不存在，导出服务旧版只按绝对路径解析发起页，导致 `/api/snapshot` 与 `/api/asset` 全返 400、「一键复制全文」**一张图都取不到**（toast 还只说"生成失败"）。服务端 `_resolve_base_html()` 必须**再按项目目录相对解一次**。

> 任何一档降级都要在 toast 里讲清楚丢了什么（§2.8 降级三档），不许静默失败。

---

### 2.10 飞书原生分栏同步（飞书交付必做 · 禁止手动补图）

> **适用范围：** 用户要求把 PRD 交付到飞书，并要求原型 1/3、页面元素 2/3 并排时，走本节；§2.8 的剪贴板路径只作为钉钉/Word 等通用交付。飞书 HTML 导入会丢弃任意表格单元格内的图片，`rowspan`、data URL、HTTP 图片、列宽都救不了；**不要要求用户拖图补图，也不要把原型图放进表格单元格。**

**① 交付结构：** 每个 `table.pe-split` 转为飞书原生 `Grid(24) → GridColumn(25) ×2`。左栏 `width_ratio=33`，含标题文本和独立 `Image(27)`；右栏 `width_ratio=67`，含标题文本和独立 `Table(31) → TableCell(32)`。图片与表格是兄弟块，不嵌套。
- **表头只创建一次，无表头表格不补空行。** 浏览器模型用 `hasHeader` 标记是否真有表头；有表头时 `rows` 已包含表头，服务端兼容“rows 不含表头”的输入。若 `rows[0] == headers`，去掉该行后统一 `[headers] + data_rows`；无表头时 `rows` 只含数据，直接使用，禁止补空白表头行。`row_size` 必须等于真实行数。
- **目录层级。** `h5 流程说明`、`h5 界面原型` 和 Grid 左栏「界面原型」都映射为加粗正文 Text，不进飞书目录；其余 h5 块标题（需求描述/页面元素/功能逻辑等）同样映射为加粗正文，Grid 右栏「页面元素」也用加粗 Text。一级模块标题与二级功能页标题保留原有目录层级。
- **图片下方不输出标题。** iframe 的 `title`、img 的 `alt` 仅用于取图与无障碍，不作为 caption 写进飞书，避免流程图下方重复出现「xx功能流程图」。
- **只保留项目级链接。** 项目信息表格中的原型链接必须保留为带 `text_element_style.link.url` 的 Text；具体功能页原型图下方不再输出「打开可点击原型」链接，避免无效入口。飞书会在创建块时静默丢弃链接，必须先创建 Text 块，再 PATCH `update_text_elements` 写入链接，最后回读确认。若链接指向 `127.0.0.1` / `localhost`，它只在本机导出服务运行时有效，不得声称可在其它设备打开。

**② 凭证与权限：**
- 凭证保存在项目 `.handoff/feishu-credentials.json`，内容仅 `app_id` / `app_secret`；POSIX 权限必须 `0600`，不打印、不写文档、不提交。可用 `PM_FEISHU_CREDENTIALS` 指向同格式文件。
- 应用需开通**应用身份**的 `docx:document` 与素材上传所需 `drive:drive`；仅开通用户身份权限不能用 `tenant_access_token`。
- 用 `POST /open-apis/auth/v3/tenant_access_token/internal` 取令牌；该接口令牌在响应顶层，不在 `data` 中。

**③ 同步链路：** PRD 按钮从当前 DOM 收集结构化模型（包含未保存编辑）→ `POST /api/feishu-sync` → 创建文档 → 普通标题/段落/列表/表格逐块写入 → 每个分栏按下面顺序构建 → 返回文档 URL。截图仍只通过 `/api/snapshot` 和 `/api/asset` 获取，不新增前端截图库。

**④ 已验证的 API 细节（缺一个就报 schema mismatch / invalid param）：**
- 文本块类型 2 用 `text`；标题 3–11 分别用 `heading1`…`heading9`；列表 12/13 用 `bullet`/`ordered`；引用 15 用 `quote`。不能都给 `text` 字段。
- `GridColumn` 的 `width_ratio` 必须显式提供。GridColumn 和 TableCell 都必须有至少一个子块。
- 嵌套创建用 `/blocks/:parent_id/descendant`，`children_id` 只放第一层临时 ID，`descendants` 放全部层级。表格后代块顺序必须为 **Table → 全部 TableCell → 全部单元格文本**。
- Table property 显式给 `row_size`、`column_size`、`column_width`；五列元素表可用总宽 600 的分配。
- 图片必须先创建真实 Image block，再 `POST /drive/v1/medias/upload_all`（`parent_type=docx_image`、`parent_node=真实图片块 ID`），最后 `PATCH` 图片块 `replace_image.token`。临时 ID 不能作为上传 parent_node。
- 子块追加显式传 `index=-1`；Grid 左栏图片插在标题后传 `index=1`。

**⑤ 隐私与验收：**
- 默认**不修改公开分享权限**。只有用户明确要求公开时才调用权限接口；否则提示在飞书内添加协作者。
- 回读全部 blocks，确认 Grid=2 栏、比例 33/67、Image 的 parent 是左栏且 token 已绑定、Table 的 parent 是右栏、TableCell 内无图片。
- 桌面 Feishu（至少 1440px 视口）目视确认左右并排；Qoder 内置浏览器约 525px 时可能只显示首栏，这是窄窗口渲染差异，不能据此判 API 失败，也不能把它当桌面验收截图。
- 失败时保留已创建文档 ID 和 URL，避免用户重复点击后找不到半成品；不得自动删除文档。

---

## 步骤三：产出原型

### 3.1 规范

1. 根据PRD中的详细方案设计交互原型
2. 使用 **HTML单文件** 实现所有页面状态，通过 URL hash 切换视图，如：
   - `prototype.html#home`
   - `prototype.html#camera`
   - `prototype.html#result-success`
3. 无 hash 打开时默认平铺展示全部页面状态，便于评审和截图；带 hash 时只展示对应页面
4. 技术栈：**Tailwind CSS + Font Awesome**（CDN引入），无需构建工具
5. **极度重要（真实渲染导出）：** 页面内建悬浮导出按钮 `📸 一键导出所有截图`，仅在平铺模式下显示；按钮必须接入 `../scripts/prototype-export-client.js`，优先调用本地 `scripts/prototype_server.py`，用 Playwright/Chromium 对真实 HTML 渲染结果截图，不再用 `html-to-image` / `html2canvas` 作为默认导出方案。
6. **极度重要（保存路径与命名）：** 导出 PNG 自动保存到该需求自己的目录 `[需求名]/原型截图/`（由导出服务根据原型 HTML 所在位置自动推导）；文件名优先使用原型下方 `.device-label`，其次使用 `.page-title` / 注释中的界面名称，保证和界面名称一致。
   > **极度重要（截图目录是 PM 的资产目录，不许通配符清场）：** 每轮导出前清理上一轮产物时，**只能删本 HTML 在 `.export-manifest.json` 里登记过的文件名**，绝不能用 `*.png` 把整个 `原型截图/` 清空。
   > **实测踩过（删了 8 张补 1 张）：** `原型截图/` 里同时存放 PM 手工产物。用 `[需求名]-shots.html`（状态可寻址的截图版）按 hash 一个状态一张手截、手工命名（`01-详情页.png` 等），PRD 的「原型」列直接 `<img>` 引这些名字。而对 `[需求名]-prototype.html` 跑一次导出时，它本身没有 `.device` 节点、只出 1 张整页图，`*.png` 却把那 8 张全删了，PRD 当场变成碎图，且**这些图不在 git 里，删了就没了**。


7. **极度重要（导出服务）：** 项目根目录提供两个双击入口——macOS 的 `启动原型导出服务.command` 和 Windows 的 `启动原型导出服务.bat`。服务端口由项目确定性推导（不是固定的 8765），页面通过 `scripts/pm-runtime-config.js` 拿到实际地址，**不要在原型或 PRD 里写死任何端口号**。点导出时若服务未响应，按钮需显示"正在连接导出服务"，并按访问者的平台提示对应的那个入口（客户端已按 `navigator.userAgent` 自动选词）。浏览器安全限制下，HTML 不能直接启动 Python 进程，得有个东西在启动器端口上应答：**macOS 上这个角色由 launchd 担任**（安装时已默认注册按需启动器，socket 激活、空闲零进程），所以点导出会自动起服务，不需要先双击入口；Windows 上没有这一层，必须先双击 `.bat` 并保持窗口开着。
8. 同时保留 `trigger-export` 的 `postMessage` 监听，以兼容 iframe 嵌入场景；无 hash 时 body 加 `.tiled` class 平铺展示所有 `.device`，有 hash 时只显示对应单页。
9. **极度重要（单页模式 CSS 陷阱）：** 单页模式下**禁止**对 `.gallery` 等包裹容器设置 `display: none`，否则内部 `.device` 即使有 `!important` 也不会显示（CSS 继承：父隐藏则子不可见）。正确做法：保持 `.gallery` 为 `display: block`，隐藏每个 `.device-wrapper`，仅对 `.device-wrapper.active` 设置 `display: flex`。JS init 中通过 `device.closest('.device-wrapper')` 找到父容器加 `active` 类。
10. 保存路径：`[需求名]/原型/[需求名]-prototype.html`（相对于项目根目录）
11. 原型 HTML 底部必须加入 `<script src="../../scripts/prototype-export-client.js?v=YYYYMMDD"></script>`，导出按钮使用 `id="exportFab"` 或 `.export-btn`，不要绑定旧的 `html-to-image` 导出函数。
    > **路径说明：** 原型位于 `[需求名]/原型/`，而导出脚本在项目根目录 `scripts/` 共享，因此需 `../../`（退两级）回到根目录再进 `scripts/`。
12. **极度重要（原型 ↔ PRD 内容对齐）：** 原型中展示的所有文案、数据、状态标签、按钮文字、提示信息必须与 PRD「六、详细方案」中对应功能节的页面元素表、需求描述逐条一致。具体对齐规则：
    - **文案对齐**：原型中的标题、按钮文字、提示文案、空状态文案必须与 PRD 描述中的文字完全一致，不允许原型上写"开始分析"而 PRD 写"立即分析"
    - **数据对齐**：原型中使用的示例数据（如"剩余额度 8/10次"、"综合得分 82分"）必须与 PRD 描述中提到的数据保持一致
    - **状态对齐**：原型中展示的状态标签（已完成/分析中/失败等）及其颜色必须与 PRD 描述的状态定义一致
    - **流程对齐**：原型中的页面跳转逻辑（点击A → 跳转到B）必须与 PRD 描述的交互流程一致

### 3.2 设计规范

- 视觉风格根据产品品牌、目标用户和使用场景确定，统一主色、字体、圆角、阴影和状态色，不预设行业配色
- 原型容器尺寸必须与真实业务端一致，**不要默认套手机竖屏**；桌面工作台、大屏或横屏应用应使用对应的真实比例
- 无 hash 预览场景下，页面容器需要支持多页平铺；iframe 单页预览场景再按 hash 精确展示
- 容器使用 `.device` 类；建议通过 `.gallery-mode` 和 `.single-mode` 两种状态切换展示方式
- 若页面使用字体图标、彩色图标按钮或状态徽标，必须提前考虑导出后的还原效果，优先采用内联 SVG 或为导出单独准备 fallback

### 3.3 嵌入PRD的方式

> **两种形态都合法，按素材实际情况选（§2.3）：**
> - **高清截图**（已有稳定截图、或原型依赖后端跑不起来时优先）：
>   ```html
>   <img class="proto-shot" src="../原型截图/[需求名]-signin.png" alt="签到结果" width="1672" height="941">
>   ```
>   配 `.proto-shot{max-width:100%;height:auto;border-radius:8px;}`。**`width`/`height` 写真实像素**，避免加载抖动，并让 §2.8 复制出图尺寸正确。**不要为了"统一成 iframe"而把已有的高清截图换掉**；截图是 §2.10 飞书同步的稳定图片来源。
> - **可交互 iframe**（需要评审时直接点）：等比缩放容器写法见下。

原型通过 **等比例缩放容器 + `<iframe>`** 嵌入到 PRD 表格对应行的「原型」列：

```html
<div class=”prototype-frame” data-pw=”375” data-ph=”700”>
  <iframe 
    class=”prototype-iframe”
    src=”../原型/[需求名]-prototype.html#page-id”>
  </iframe>
</div>
```

> **⚠️ 关键实现约束（踩坑记录）：**
>
> **禁止使用 CSS 变量 + calc 来设置 iframe 尺寸。** `calc(var(--prototype-width) * 1px)` 这种 unitless 变量乘 px 的写法在多数浏览器中不生效，会导致原型区域一片空白。
>
> **正确做法：** 原始宽高通过 `data-pw` / `data-ph` data 属性传递，由 JS 读取后显式设置 iframe 的 `width`、`height`（带 px 单位）和 `transform: scale()`。

**CSS 规范：**
```css
.prototype-frame {
  position: relative; overflow: hidden; border-radius: 8px;
  background: #f5f5f5; width: 320px; /* 默认预览宽度 */
}
.prototype-iframe {
  position: absolute; top: 0; left: 0;
  border: none; background: transparent;
  transform-origin: top left;
}
```

**JS 缩放逻辑（必须内嵌在 PRD HTML 底部）：**
```js
function scalePrototypes() {
  document.querySelectorAll('.prototype-frame').forEach(frame => {
    const pw = parseInt(frame.dataset.pw) || 375;
    const ph = parseInt(frame.dataset.ph) || 700;
    const iframe = frame.querySelector('.prototype-iframe');
    if (!iframe) return;
    iframe.style.width = pw + 'px';
    iframe.style.height = ph + 'px';
    const containerWidth = frame.clientWidth || 320;
    const scale = containerWidth / pw;
    iframe.style.transform = 'scale(' + scale + ')';
    frame.style.height = Math.round(ph * scale) + 'px';
  });
}
window.addEventListener('load', scalePrototypes);
window.addEventListener('resize', scalePrototypes);
setTimeout(scalePrototypes, 500); // 兜底：确保 iframe 加载后尺寸正确
```

> **其他注意事项：**
> - 鼠标 hover 到原型右下角区域时出现可拖拽缩放的交互提示，不要展示常驻箭头或按钮。
> - 用户拖拽任意一个原型后，当前 PRD 页面中的所有原型预览都要保持统一比例同步变化，不能只改当前这一张。
> - 原型 iframe 宽和对应容器尺寸要跟随缩放一起自动变化，不允许出现”原型变大了，但容器边界还得手动再拉”的情况。
> - 不要额外做全局”缩放操作面板”。
> - `border: none; background: transparent;` 去除外框，避免双重边框视觉问题。
> - 相对路径基于 PRD 文件所在目录（`[需求名]/需求文档/`）往上一级，再进同需求的 `[需求名]/原型/` 目录。PRD 与原型同属一个需求顶层目录、互为同级，故 iframe 的 `src` 仍写 `../原型/[需求名]-prototype.html#page-id`（路径值不变）。

### 3.4 原型交互增强规范

#### 3.4.1 Tab 切换模式

当多个关联页面属于同一层级时（如 报告概览/明细分析/行动计划），**合并为单页 + Tab 面板切换**，而非拆成独立页面。

**HTML 结构模式：**
```html
<!-- Tab 切换栏 -->
<div id="xxxTabs" style="background:#F0F0F5;border-radius:12px;padding:3px;display:flex">
  <div class="xxx-seg active" data-tab="tab-a" style="flex:1;...">标签A</div>
  <div class="xxx-seg" data-tab="tab-b" style="flex:1;...">标签B</div>
  <div class="xxx-seg" data-tab="tab-c" style="flex:1;...">标签C</div>
</div>
<!-- Tab 面板 -->
<div id="tab-a" class="xxx-panel">面板A内容</div>
<div id="tab-b" class="xxx-panel" style="display:none">面板B内容</div>
<div id="tab-c" class="xxx-panel" style="display:none">面板C内容</div>
```

**CSS：**
```css
.xxx-seg { color: #8E8EA0; background: none; font-weight: 500; transition: all .2s; }
.xxx-seg.active { background: #fff; font-weight: 600; color: #1a1a2e; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
```

**JS：**
```js
// 共享切换函数
function switchTab(tabId) {
  document.querySelectorAll('.xxx-seg').forEach(s => s.classList.toggle('active', s.dataset.tab === tabId));
  document.querySelectorAll('.xxx-panel').forEach(p => p.style.display = 'none');
  var target = document.getElementById(tabId);
  if (target) target.style.display = '';
}
// 绑定点击
document.querySelectorAll('.xxx-seg').forEach(seg => {
  seg.addEventListener('click', function() { switchTab(this.dataset.tab); });
});
```

**适用场景：** 报告类（多维度展示）、设置类（分类配置）、详情类（多Tab信息）。

#### 3.4.2 PostMessage 双向通信协议（PRD ↔ 原型 iframe）

**原型 → PRD（页面切换通知）：**
```js
// 原型内部：页面切换时
window.parent.postMessage({ type: 'page-changed', page: 'report-overview' }, '*');
// 原型内部：Tab 切换时（附带 tab 字段）
window.parent.postMessage({ type: 'page-changed', page: 'report-overview', tab: 'tab-errors' }, '*');
```

**PRD → 原型（导航指令）：**
```js
// PRD 页面选择器切换时
frame.contentWindow.postMessage({ type: 'navigate', page: 'camera' }, '*');
```

**Tab 别名映射（向后兼容）：** 当页面合并为 Tab 后，旧的页面名需要映射到新的 Tab ID：
```js
const tabAliases = { 'report-errors': 'tab-errors', 'report-plan': 'tab-plan' };
// 收到 navigate 指令时：若命中 alias 则跳到目标页 + 切换 Tab
if (tabAliases[page]) { navigateTo('report-overview'); switchTab(tabAliases[page]); }
```

**PRD 侧同步处理：** PRD 的消息监听器需要根据 `tab` 字段反查选择器显示值：
```js
const tabToAlias = { 'tab-overview': 'report-overview', 'tab-errors': 'report-errors', 'tab-plan': 'report-plan' };
window.addEventListener('message', function(e) {
  if (e.data && e.data.type === 'page-changed') {
    const sel = document.getElementById('pageSelect');
    if (sel) sel.value = (e.data.tab && tabToAlias[e.data.tab]) ? tabToAlias[e.data.tab] : e.data.page;
  }
});
```

### 3.5 Pencil 高保真设计（可选增强）

> Pencil 是内置 MCP 协议的设计工具，Claude Code 通过 MCP 直接调用其设计能力，可以产出比纯 HTML 更精美的高保真原型。

#### 3.5.1 触发与选择

HTML 原型完成后，**主动询问用户**是否需要 Pencil 增强：

> HTML 交互原型已完成。需要用 Pencil 生成高保真设计稿吗？
> - **使用 Pencil**：设计效果更精美，可导出高清截图，适合对外评审
> - **跳过 Pencil**：直接使用 HTML 原型，适合内部快速迭代
>
> （如果你的电脑没有安装 Pencil，可以跳过，后续随时补做）

用户选择使用 Pencil 后，进入环境检测流程。

#### 3.5.2 Pencil 环境检测与安装引导

**自动检测流程：**

```
用户选择使用 Pencil
    ↓
检测 /Applications/Pencil.app 是否存在
    ├─ 不存在 → 引导安装 Pencil（见下方）
    └─ 存在 → 检测 Pencil 是否正在运行（ps aux | grep Pencil）
         ├─ 未运行 → 提示用户：「请先打开 Pencil 应用，打开后告诉我」
         └─ 已运行 → 检测 MCP 连接是否可用
              ├─ MCP 不可用 → 检查 .mcp.json 配置 + 尝试 WebSocket 直连降级
              └─ MCP 可用 → 开始 Pencil 设计流程 ✅
```

**Pencil 安装引导（未安装时展示）：**

> **Pencil 安装步骤：**
> 1. 前往 Pencil 官网下载 Mac 版安装包
> 2. 将 Pencil.app 拖入 `/Applications/` 目录
> 3. 首次打开后，在 Pencil 设置中启用 **MCP Server**（会自动生成 `~/.pencil/mcp/` 目录）
> 4. 在项目根目录创建 `.mcp.json` 配置文件：
> ```json
> {
>   "mcpServers": {
>     "pencil": {
>       "command": "~/.pencil/mcp/claudeCodeCLI/out/mcp-server-darwin-arm64",
>       "args": ["--app", "claudeCodeCLI", "-enable_spawn_agents"]
>     }
>   }
> }
> ```
> 5. 重启 Claude Code，确认 MCP 连接成功
>
> 安装完成后告诉我，我继续帮你画高保真原型。如果暂时不想装，可以跳过此步骤，HTML 原型不受影响。

#### 3.5.3 设计变量体系

Pencil 设计和 HTML 原型应共用同一套配色体系，确保视觉一致性。以下变量为产品无关的基础示例，实际色值根据品牌规范和目标用户调整：

| 变量 | 色值 | 用途 | HTML CSS 对应 |
|------|------|------|---------------|
| `$primary` | `#00B894` | 主色（薄荷绿） | `--color-primary` |
| `$accent` | `#0EA5E9` | 辅助色（蓝） | `--color-accent` |
| `$bg` | `#F7F8FA` | 页面背景 | `background` |
| `$border` | `#F0F0F5` | 卡片描边 | `border-color` |
| `$text-primary` | `#1A1A2E` | 主文字 | `color` |
| `$text-secondary` | `#8E8EA0` | 辅助文字 | `color` |
| `$danger` | `#FF6B6B` | 错误/失败 | 状态标签 |
| `$warning` | `#FFB946` | 警告/进行中 | 状态标签 |

- 在 Pencil 中通过 `set_variables` 设置全局变量
- 在 HTML 中确保相同色值，不要出现 Pencil 用 `#00B894` 而 HTML 用 `#00c9a7` 的不一致
- 用户可根据产品风格自定义这套变量，但两端必须同步

#### 3.5.4 Pencil 设计工作流程

```
HTML原型（已完成） + 环境检测通过
    ↓
① 打开 Pencil → open_document（新建或打开已有 .pen 文件）
    ↓
② 设置设计变量 → set_variables（写入 3.5.3 中定义的配色变量）
    ↓
③ 加载设计规范 → get_guidelines（获取可用的 guide 和 style 列表）
    ↓
④ 批量创建页面 → batch_design + spawn_agents（多页面可并行）
   · 每次 batch_design 不超过 25 个操作
   · 多页面场景用 spawn_agents 拆分为并行子任务
   · 先创建页面骨架（frame/layout），再逐步填充内容
    ↓
⑤ 截图验证 → get_screenshot（逐页截图检查效果）
   · 必须仔细检查截图：布局对齐、文字可读性、颜色一致性
   · 发现问题立即用 batch_design 修正
    ↓
⑥ 向用户展示确认
   · 将截图展示给用户，逐页确认
   · 用户提出修改意见后迭代
    ↓
⑦ 导出 PNG → export_nodes
   · 格式：PNG，2x 分辨率
   · 输出目录：[需求名]/原型截图/
   · 命名规则：[需求名]-[页面ID].png
    ↓
⑧ HTML ↔ Pencil 视觉一致性校准（见 3.5.5）
    ↓
⑨ 更新 PRD
   · 【界面原型】iframe 仍指向 HTML 原型（保持可交互预览）
   · 【界面原型】可附上 Pencil 导出的高保真截图作为视觉参考（可选）
```

#### 3.5.5 HTML ↔ Pencil 视觉一致性校准

Pencil 设计稿完成后，**必须反向校准 HTML 原型**使两端视觉一致。否则 PRD 中左侧截图和右侧 iframe 会出现明显的视觉差异。

**校准步骤：**

1. **逐页读取 Pencil 节点属性**：用 `batch_get` 读取每个页面关键节点的颜色、渐变、间距、圆角
2. **对照检查清单**：
   - 渐变色值和方向（如 `linear-gradient(135deg, #00B894, #0EA5E9)` vs `90deg`）
   - 卡片边框（Pencil 用 `border` 还是 `box-shadow`？HTML 需保持一致）
   - 状态标签配色（已完成=绿、分析中=橙、失败=红）
   - 按钮样式（渐变 vs 纯色、圆角大小）
   - 字号和字重
3. **更新 HTML CSS**：逐一修正差异，保持 HTML 原型的交互能力不变
4. **刷新 PRD 验证**：在 PRD 双栏预览中确认左右一致

#### 3.5.6 MCP 工具调用参考

| 步骤 | MCP 工具 | 用途 |
|------|----------|------|
| 打开文件 | `open_document` | 传入 .pen 文件路径，或 `"new"` 新建 |
| 了解规范 | `get_guidelines` | 先不传参获取列表，再按名称加载具体 guide/style |
| 了解结构 | `get_editor_state` | 获取当前画布状态，首次必须 `include_schema: true` |
| 读取节点 | `batch_get` | 查询已有节点、设计系统组件列表 |
| 设计操作 | `batch_design` | I()插入、U()更新、C()复制、R()替换、D()删除、G()生成图片 |
| 并行设计 | `spawn_agents` | 多页面/多区块拆分为并行 Agent |
| 截图检查 | `get_screenshot` | 传入 nodeId 获取截图验证 |
| 布局检查 | `snapshot_layout` | 检查对齐和溢出问题 |
| 导出图片 | `export_nodes` | 导出 PNG/JPEG/WEBP/PDF |
| 设计变量 | `get_variables` / `set_variables` | 管理全局颜色、字体等主题变量 |

#### 3.5.7 文件路径约定

| 文件类型 | 路径 | 说明 |
|----------|------|------|
| Pencil 源文件 | `[需求名]/原型/[需求名].pen` | 设计源文件，可反复编辑 |
| 导出截图 | `[需求名]/原型截图/[需求名]-[页面ID].png` | 2x 分辨率 PNG |
| HTML 原型 | `[需求名]/原型/[需求名]-prototype.html` | 保持可交互，视觉对齐 Pencil 稿 |

#### 3.5.8 注意事项

1. **HTML 原型是主交付物**：Pencil 设计是视觉增强，HTML 原型仍然是 PRD 中嵌入的主要载体。没有 Pencil 不影响整个工作流运转
2. **Pencil 必须处于打开状态**：MCP 工具依赖 Pencil 应用运行，调用前确认 Pencil 已启动
3. **batch_design 操作上限**：单次不超过 25 个操作，大设计拆分多次调用
4. **binding 命名**：每次 batch_design 调用必须使用全新的 binding 名称，禁止跨调用复用
5. **图片节点**：没有 `image` 类型节点，图片通过 `G()` 操作应用为 frame/rectangle 的 fill
6. **spawn_agents 并行**：创建 N 个页面时，spawn N-1 个 Agent，当前会话做最后一个
7. **截图必查**：每次设计操作后必须 `get_screenshot` 验证，不能盲写
8. **设计变量同步**：Pencil 和 HTML 必须使用同一套色值，见 3.5.3

#### 3.5.9 MCP 连接故障排查

当 MCP 连接不可用时，按以下顺序排查：

1. **检查 Pencil 是否运行**：`ps aux | grep -i pencil`
2. **检查 .mcp.json 配置**：确认 `command` 路径指向 `~/.pencil/mcp/claudeCodeCLI/out/mcp-server-darwin-arm64`
3. **检查是否有僵尸进程**：`ps aux | grep mcp-server` 查看是否有多个残留进程，用 `kill` 清理
4. **重启 Claude Code**：退出并重新进入，让 MCP 重新建立连接
5. **WebSocket 直连降级**：若 MCP bridge 始终无法恢复，可通过 Python websockets 直连 Pencil：
   - 连接地址：`ws://[::1]:61969/`
   - 认证：发送 `{"type": "identify", "app": "claudeCodeCLI"}` 获取 `client_id`
   - 调用格式：`{"request_id": "xxx", "client_id": "xxx", "name": "get-editor-state", "payload": {...}}`
   - 方法名使用 **kebab-case**（如 `batch-design`、`export-nodes`），不是 snake_case

### 3.6 原型完成后一致性自查（极度重要）

原型 HTML 全部绘制完成后，**必须逐页对照 PRD 进行一致性校验**，校验通过后才能进入下一步。

#### 自查流程

```
原型绘制完成
    ↓
逐页读取原型 HTML 中的文案/数据/状态
    ↓
对照 PRD「六、详细方案」中对应功能节的页面元素表与需求描述
    ↓
发现不一致？
    ├─ 原型错误 → 修改原型 HTML
    └─ PRD 描述不够准确 → 修改 PRD 对应功能节
    ↓
全部一致 → 进入步骤四
```

#### 逐页校验检查项

对每个原型页面，依次检查：

| # | 检查项 | 说明 |
|---|--------|------|
| 1 | 页面标题/导航栏标题 | 与 PRD 二级功能名一致 |
| 2 | 按钮文字 | 与 PRD 描述中的操作文案一致 |
| 3 | 提示文案/说明文字 | 包括 Toast、弹窗内容、空状态提示 |
| 4 | 示例数据 | 列表项名称、数值、日期等 |
| 5 | 状态标签 | 文字 + 颜色 与 PRD 状态定义一致 |
| 6 | 页面跳转目标 | data-goto / hash 跳转与 PRD 流程一致 |
| 7 | Tab/分段标签 | 标签文字和数量与 PRD 一致 |

#### 交付声明

校验完成后，在回复中附上一致性确认：

> ✅ 原型 ↔ PRD 一致性校验完成，共 N 个页面已逐一核对，全部通过。

### 3.7 原型可编辑模式与变更同步（必做）

用户可能自己改原型。每个原型文件必须在导入导出客户端之后引入编辑客户端：

```html
<script src="../../scripts/prototype-export-client.js?v=…"></script>
<script src="../../scripts/prototype-edit-client.js?v=…"></script>
```

#### 3.7.1 编辑能力（客户端已实现，勿在原型里重复造）

- 仅平铺模式显示左下角「✏️ 编辑原型」；单页（`#page-id`）模式隐藏，PRD 双栏预览里不出现。
- 可控文案原地编辑：`.nav-title .intro .dev-name .t .dev-sub .badge .logout-btn .sheet-title .sheet-body .btn .link-btn .empty-title .empty-sub .kicked-title .kicked-sub .statusbar>span:first-child`。`.dev-name` 的文本必须包在 `<span class="t">` 里，徽标放 `t` 外；可编辑一律 `contenteditable="plaintext-only"`。
- 每张设备卡片右上角 ↑ ↓ ✕（编辑态给卡片顶部预留 44px 操作区），列表底部「＋ 添加设备卡片」复制最后一张可下线卡片。
- 有 `.sheet-mask` 的页面，屏内右下角悬浮「👁 预览弹层」，用于打开弹层并编辑弹层文案（弹层按钮在编辑态不触发业务动作）。
- **编辑态必须隐藏「📸 一键导出所有截图」**：导出客户端在 document 捕获阶段注册且 `stopImmediatePropagation`，后注册的拦截器无效，只能在进入编辑时把按钮 `display:none`、退出时恢复（保存克隆里也要还原，别把 `display:none` 存进文件）。
- 编辑控件全部是 `.pm-*` 节点（`pm-proto-toolbar / pm-card-ctl / pm-add-card / pm-overlay-toggle / pm-edit-toast / pm-proto-edit-style`），保存时整体剥离；`.sheet-mask` 保存时强制 `hidden`。

#### 3.7.2 保存产物

「💾 保存修改」下载**一份同名 HTML**，内部带改动清单，无需第二个文件：

```html
<script type="application/json" id="pm-proto-changes">
{ "generator":"pm-proto-edit", "savedAt":"…", "file":"…-prototype.html",
  "screens":[{ "screenId":"devices", "screen":"P1 · …",
    "textChanges":[{"card":"iPad Air","element":"div.dev-sub","from":"…","to":"…"}],
    "cards":{"before":["…"],"after":["…"],"added":[],"removed":[],"reordered":false} }] }
</script>
```

无改动时不下载。保存后自动退出编辑并重建基线。用户只需把下载的 HTML 覆盖回原型文件夹。

#### 3.7.3 用户改完后的同步流程（agent 必做）

1. 覆盖前先把当前原型备份到 `.handoff/prototype-baseline.html`（每轮一份，便于 diff）。
2. 接收用户放回的新 HTML，替换 `[需求名]/原型/[需求名]-prototype.html`，并解析 `#pm-proto-changes` + 与基线 diff 互相印证。
3. 按改动逐项同步 PRD：
   - 文案 → 页面元素表的元素说明/交互说明、需求描述、文案规范；
   - 卡片增删/排序 → 元素表、边界说明（空态、上限）、示例数据；
   - 新增/删除页面或弹层 → 功能清单、详细方案分节、业务流程图与各节流程说明里的流程图；
   - 交互或流程变化 → 对应流程说明里的流程图与整体流程。
4. 重新导出原型截图，替换 `原型截图/` 旧图；PRD 里 `img.proto-shot` 的 `width/height` 用新图真实像素。
5. 跑 `validate_prd.py`；升 PRD 版本并写版本记录（修订说明写清原型改了什么、文档跟改了哪些章节）。
6. 在 `[需求名]/沟通记录.md` 追加一条。

#### 3.7.4 双源约定（Pencil 可选）

HTML 原型是**功能与文案的唯一事实源**，PRD 引用它导出的截图；Pencil（用户安装并接通 MCP 后按 §3.5 接入）只作**视觉源**，视觉定稿后回写 HTML，两边不同时改。Axure `.rp` 是闭源二进制格式，任何流程都不生成。

---

## 步骤四：产出流程图与交互流程图（均可裁剪）+ 时序图章节规范

> **前置判断：** 本步骤覆盖 PRD 三个按需裁剪章节（见 2.2 / 1.3.1）：「四、业务流程图」（Mermaid 文件，业务逻辑层，§4.1–4.5）、「五、交互流程图」（界面跳转链路层，独立 HTML，§4.6）与「八、时序图」（端侧编排层，研发/测试向，**PRD 内 Mermaid 源码文本章节**，§4.7）。三者各自独立裁剪：省略哪章就跳过对应小节；前两者都省略则不产出 `[需求名]/流程图/` 目录。以下规范仅对保留的章节执行。

### 4.1 规范与视觉风格（**核心：不要用 Mermaid 默认主题**）

> **踩坑记录：** 旧版流程图直接用 `theme:'default'`，出来是**深紫块 + 粗黑线 + 白字**的 Mermaid 出厂样，和 PRD 的浅色文档体系完全脱节——放到 PRD 里像贴错图。**故把视觉风格固化为下面这套「浅底·细描边·圆角·直角连线」**，与交互流程图、PRD 三处保持同一套观感。

**① 文件与渲染：**
1. 使用 **Mermaid** 语法绘制，保存为独立 HTML 文件
2. `mermaid.esm.min.mjs` 通过 jsdelivr CDN 引入
3. 每个图表是独立的 `<div class="chart-container">` 块
4. 文件命名与保存路径：
   - **整体业务流程图**（PRD「业务流程图」章节用）：`[需求名]/流程图/[需求名]-flow.html`
   - **功能流程图**（每个功能节【流程说明】用）：`[需求名]/流程图/[需求名]-flow-<模块序号>.<功能序号>.html`，编号与 PRD 详细方案的 h4 编号一致（如 `登录设备管理-flow-6.1.1.html`）；一个文件只放一张图，**不加大标题外壳**，常规控制在 340–1200px，超出允许内部滚动
5. 每个图块带「复制 Mermaid / 编辑源码」工具栏（见 ⑥），源码即编辑入口
6. **PRD 中必须有图，禁止文字步骤替代**：业务流程图章节与每个功能节的【流程说明】都嵌入渲染好的 HTML（写法见 §4.4），评审打开 PRD 直接看图；只有确实画不出图的功能节，才在同一块内用分步文字回退，且分支要写全

**② 页面外壳（与交互流程图 / PRD 同款）：**
```css
body {
  font-family: "Microsoft YaHei", "微软雅黑", "PingFang SC", "Hiragino Sans GB", sans-serif;
  background: #f8f8fc; padding: 32px 24px; margin: 0; color: #30285b;
}
.chart-container {
  background: #fff; border-radius: 14px; padding: 28px 24px;
  border: 1px solid #ece9f6; box-shadow: 0 2px 12px rgba(48,40,91,.05);
  max-width: 1200px; margin: 0 auto 24px;
}
h1 { font-size: 22px; font-weight: 700; color: #30285b; text-align: center; margin: 0 0 6px; }
.subtitle { font-size: 13px; color: #8b86a3; text-align: center; margin: 0 0 22px; }
```
> **禁用**：`linear-gradient` 背景、`box-shadow` 重投影、彩色实心大色块、圆角超过 16px 的气泡。整套观感是"文档里的一页"，不是"宣传页的一张图"。

**③ Mermaid 主题（`themeVariables` 固定，只改 `--flow-accent` 一处配主色）：**
```js
mermaid.initialize({
  startOnLoad: true,
  securityLevel: 'loose',
  theme: 'base',                       // 必须是 base，default 会把节点涂成深紫
  themeVariables: {
    primaryColor:        '#faf9ff',    // 节点底色：极浅，不是色块
    primaryBorderColor:  '#cbc4e7',    // 节点描边：细，浅紫灰
    primaryTextColor:    '#30285b',    // 节点文字：深墨紫，不是白字
    lineColor:           '#8d82b1',    // 连线：中紫灰，1.8px
    textColor:           '#30285b',
    fontSize:            '15px',
    fontFamily:          '"Microsoft YaHei","微软雅黑","PingFang SC",sans-serif'
  },
  flowchart: { useMaxWidth: false, htmlLabels: true, curve: 'linear', nodeSpacing: 60, rankSpacing: 70, padding: 18 },
  sequence:  { mirrorActors: false, messageMargin: 40 }
});
```
- **`curve: 'linear'`**：连线走**直角折线**，禁止 `'basis'`/曲线（曲线在多分支时相互交叉压节点，评审看不清，也违反 §4.6 ③ 的同一条约定）。
- **节点用「浅底 + 细描边 + 深字」，不用实心色块。** 需要区分类型时靠**形状**（`[]` 流程 / `{}` 判断 / `([])` 起止），不靠填充色。
- 只有"开始/结束"这类终点节点允许 `classDef` 给一个浅色填充（如 `fill:#efeaff,stroke:#b9aee6`），**全局实心色块不超过 1 类**。

**④ 间距（防遮挡的硬性下限）：**
- `nodeSpacing: 60`、`rankSpacing: 70` 是**下限**；节点标签偏长时继续调大，不要靠缩小字号解决。
- 连线标签两侧必须留白：Mermaid 用 `edgeLabelBackground` 或 `%%{init}%%` 指定与容器同色，标签不得骑在线上压字。
- **画布宁可拉宽，不许把字挤小。** `useMaxWidth: false` 保留真实宽度，靠 PRD 的 iframe 横向滚动 / 缩放来看，不为了塞进列宽而全局缩字。

**⑤ 验收：** 产出后按 4.3 的清单逐条核，并在浏览器里**放大到 100% 看一眼**——小于 100% 时任何遮挡和模糊都看不出来（同 §2.8 ⑤ 的教训）。

**⑥ 可编辑 + 飞书兼容（Mermaid 源码就是编辑入口）：**
- 每个图块带一个小工具栏：`📋 复制 Mermaid` 与 `✏️ 编辑源码`。源码原文保存在页面内（`<script type="text/plain" class="mermaid-src">`），复制按钮直接复制原文。
- 点「编辑源码」展开 textarea，改完点「应用」：调 `mermaid.render` 重新渲染并替换图块，复制内容同步更新。流程图因此在浏览器里就能改分支、改文案，不必重新生成文件。
- **飞书**：飞书文档不支持直接输入 Mermaid 渲染，但插入「文本绘图」小组件后粘贴 Mermaid 源码即可生成流程图（飞书官方支持）。注意小组件对 `themeVariables` 等高级样式支持有限，视觉可能退化为默认主题，**结构与文字不受影响**；要在飞书里拖拽微调，按源码在小组件/白板里重搭。
- 交互流程图（§4.6）是含实况 iframe 的自定义画布，**无法导出 Mermaid**：飞书场景用导出截图，或按节点与箭头清单在飞书白板重搭。

### 4.2 常用图表类型

| 图表类型 | Mermaid关键字 | 适用场景 |
|----------|--------------|----------|
| 时序图 | `sequenceDiagram` | 多角色/多系统交互（用户→客户端→服务端→AI） |
| 活动/流程图 | `flowchart TD` | 单用户操作路径、异常分支处理 |
| 状态图 | `stateDiagram` | 订单/任务状态流转 |

### 4.3 交付前必须逐项核对（**遮挡与越界零容忍**）

**① 语法层：**
- 活动图中若节点标签含有 `()` 等特殊字符，容易触发 **Syntax error**，建议将此类图表拆分为独立文件，逐一验证
- 流程图节点标签如包含中文括号或引号，先用浏览器渲染验证后再嵌入
- 渲染报错的**先修语法，不要直接删图或删分支**（§4.1 ⑤）——删掉的分支就是漏写的需求

**② 视觉层（逐条打勾，任一不过就不能交付）：**

| # | 检查项 | 怎么算不合格 |
|---|--------|--------------|
| 1 | **无文字遮挡** | 任何连线压住节点文字、标签压住连线、标签之间互相重叠（这正是 §4.6 交互流程图反复踩的坑，业务流程图同样要查） |
| 2 | **无画布越界** | 节点、标签、回流线超出画布边界被裁切；长标签撑出容器 |
| 3 | **连线不穿节点** | 连线路径穿过非起止节点的方框 |
| 4 | **直角折线** | 出现曲线/斜线（`curve` 必须为 `linear`） |
| 5 | **字号可读** | 正文级标签 < 14px；为塞进容器而缩字 = 不合格，应拉宽画布 |
| 6 | **风格统一** | 出现深紫实心块、白字、粗黑线、渐变背景（=漏改 `themeVariables`，见 §4.1 ③） |
| 7 | **主色一致** | 流程图主色与 PRD `--pm-accent`、交互流程图主色一致；换需求主色时三处一起换 |

**③ 出图前必做的两步：**
1. **放大到 100% 看一遍**——小于 100% 时遮挡和模糊看不出来（同 §2.8 ⑤）。
2. **在 PRD 的 iframe 里再看一遍**——iframe 有自己的宽度约束，容器内不遮挡不等于嵌进 PRD 后也不遮挡；放不下的**调大 iframe 高度**，不要把图压扁。

### 4.4 嵌入PRD的方式

整体业务流程图（「业务流程图」章节）：

```html
<iframe 
  src="../流程图/[需求名]-flow.html"
  style="width: 100%; height: 800px; border: none; background: transparent;">
</iframe>
```

功能流程图（详细方案每个功能节，包在 `.fn-flow` 容器里，见 §2.3.1）：

```html
<div class="fn-flow">
  <iframe src="../流程图/[需求名]-flow-6.1.1.html" title="设备列表页功能流程图" loading="lazy"></iframe>
</div>
```

### 4.5 导出截图必走本地导出服务（必做 · 踩坑记录）

> **背景（踩坑记录）：** 流程图常常比视口高很多。若导出按钮**直接在浏览器里用 `html-to-image`/`html2canvas` 截 `.chart-container`**，长图会被**截掉一半**（受浏览器画布尺寸/视口限制）。项目早已为此做了**本地导出服务**（`scripts/prototype_server.py`，Playwright 对每个 `.chart-container` 做**整元素截图**，不受视口高度限制），却容易在新生成流程图时漏接，退化成半张图。**故固化为必做项。**

**① 每个流程图 HTML 必须接入导出服务客户端**（与原型导出同一套）：
```html
<button class="export-btn" onclick="exportChart()">📸 导出截图</button>
<!-- 路径取决于嵌套层级：[需求名]/流程图/ 下为 ../../scripts/；旧扁平 流程图/ 下为 ../scripts/ -->
<script src="../../scripts/prototype-export-client.js?v=YYYYMMDD-flow"></script>
```
- 客户端会在**捕获阶段**拦截 `.export-btn`/`.export-fab`/`#exportFab` 的点击，转而 POST `/api/screenshot` 到本项目的服务地址（端口从 `scripts/pm-runtime-config.js` 读取，**别写死端口**），由服务用 Playwright 截图，输出到 `[需求名]/流程图截图/`（旧扁平结构回退项目根 `流程图截图/`）。服务未启动时会自动尝试 launcher 唤起，仍失败则提示用户双击根目录的启动入口（Windows 是 `.bat`，macOS 是 `.command`）。

**② `onclick` 仅作降级兜底**：服务客户端加载时它不会触发（点击已被捕获）。兜底实现必须**服务优先 + 整图**：先 `window.exportPrototypeViaServer(btn)`，失败再 `html-to-image`，且**必须按完整 scroll 尺寸截**，否则仍是半张：
```js
async function exportChart(){
  const btn=document.querySelector('.export-btn'), t=btn.textContent, bg=btn.style.background;
  btn.textContent='⏳ 导出中...'; btn.disabled=true;
  if(window.exportPrototypeViaServer){ try{ await window.exportPrototypeViaServer(btn); return; }catch(e){ console.warn('服务导出失败，降级',e); } }
  try{
    const {toBlob}=await import('https://cdn.jsdelivr.net/npm/html-to-image@1.11.11/+esm');
    const node=document.querySelector('.chart-container'), s=2;
    const blob=await toBlob(node,{cacheBust:true,backgroundColor:'#ffffff',pixelRatio:s,
      width:node.scrollWidth,height:node.scrollHeight,canvasWidth:node.scrollWidth*s,canvasHeight:node.scrollHeight*s,style:{transform:'none'}});
    const a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download='[需求名]-流程图.png'; a.click(); URL.revokeObjectURL(a.href);
    btn.textContent='✅ 已导出';
  }catch(e){ console.error(e); btn.textContent='❌ 失败'; btn.style.background='#ef4444'; }
  setTimeout(()=>{ btn.textContent=t; btn.style.background=bg; btn.disabled=false; },2200);
}
```
**③ 自检：** 流程图产出后，按「四、原型一致性自查」同理确认导出按钮已 `include` 客户端脚本、路径层级正确（嵌套 `../../`）、点击能走服务出全图——**不允许只留裸 `html-to-image` 按钮**。

### 4.6 交互流程图（Screen Flow · 界面跳转链路整图，可裁剪）

> **前置判断：** 对应 PRD「五、交互流程图」章节，按需裁剪（见 2.2 / 1.3.1）。核心界面 ≤2 个、或页面间无跳转链路且无状态流转 → 整节跳过。
>
> **定位：** 与 §4.1 的 Mermaid 流程图**并存、各管一层**——Mermaid 管业务/时序/状态逻辑，交互流程图管「界面长什么样、从哪跳到哪」。目标是：**所有核心界面的缩略图拼成一整张图，界面之间用带触发标签的箭头连线标注跳转关系**，评审者不读正文也能看懂整条产品链路。

**① 文件与嵌入：**
- 保存路径：`[需求名]/流程图/[需求名]-screenflow.html`
- PRD「五、交互流程图」章节以 iframe 嵌入（同 §4.4 方式，高度按画布实际高度给足），一整张图即可，不拆多图
- **章节内只放 iframe，不加说明段落**：图本身自解释（箭头标签+状态机图例），导出入口等说明在 screenflow 页头自带，PRD 里不重复写"这是什么图/怎么导出"之类的引导文字
- **必须带缩放控件（放大/缩小/适配）**：右上角 `position:fixed` 一组 `📸 下载图片 / ＋ / 百分比 / － / 适配` 按钮 + 按住画布拖拽平移（节点 iframe 已 `pointer-events:none`，整个画布可抓取）。**嵌入 PRD（`self!==top`）默认"适配宽度"**，未手动缩放时窗口 resize 自动重新适配（如 PRD 开关双栏）；**独立打开默认 100%**——导出服务是独立加载页面，必须保证无缩放变换、按原尺寸截图
- **「📸 下载图片」按钮放在缩放控件组里（而非只放页头）**：页头在嵌入模式下隐藏，控件组常驻——PRD 内嵌预览里也能直接下载整张 PNG。按钮保留 `class="export-btn"` 以被导出服务客户端捕获拦截（同 §4.5，服务优先、html-to-image 兜底按原始尺寸截）
- **画布底部留白**：最外侧底部轨道的标签之下再留 ≥30px，防止贴边被 iframe/截图裁切；顶部轨道同理
- **界面节点直接用缩放 iframe 引真实原型 hash 页**（`../原型/[需求名]-prototype.html#page-id`，同级相对路径），原型改动自动同步到交互流程图，**禁止用截图 `<img>` 拼贴**（会随原型迭代失真）

**② HTML 结构：**
- 唯一画布 `<div class="chart-container screenflow-canvas">`（`position:relative`，白底，宽度按布局撑开）——**必须带 `chart-container` 类**，本地导出服务（§4.5）按该类做整元素截图，长图/宽图不裁切
- 界面节点 `.flow-node`：内含 `.node-frame`（缩放 iframe，复用 §3.3 的 `data-pw`/`data-ph` + JS 显式设宽高与 `transform:scale()` 方案，禁 CSS 变量 calc）+ `.node-label`（节点下方界面名）+ 可选 `.node-badge`（状态标记，如「首次使用」「上传成功」）
- 布局：主链路从左到右一行排开，分支/状态变体（如 非首次使用）另起一行放在对应节点下方——与示意图的排布方式一致
- 连线层 `<svg class="screenflow-svg">`：`position:absolute` 铺满画布、`pointer-events:none`，置于节点之上

**③ 防遮挡几何下限（零遮挡是硬指标，不是尽量）：**

> **踩坑记录：** 交互流程图反复出现**文案遮挡**——箭头标签骑在线上、标签压住节点、长回流线穿过中间节点。根因是"先摆节点、后补标签"，标签空间没预留。**故把下面的间距下限固化；先给标签留空间，再摆节点。**

| 量 | 下限 | 说明 |
|---|---|---|
| 同排节点水平间距 | **≥ 70px** | 留给竖直段连线 + 箭头空间 |
| 上下排节点垂直间距 | **≥ 200px** | 要容纳节点标签(≈20px) + 水平轨道 + 标签高度(≈22px) + 安全余量 |
| 节点标签与节点框 | 7px | `.node-label{margin-top:7px}` |
| 连线标签四周 padding | **≥ 9px**（左右）/ 5px（上下） | 标签白底矩形要完整包住文字，且不压线 |
| 画布四周留白 | **≥ 30px** | 最外侧轨道标签之下、之上都要留；贴边会被 iframe/截图裁切 |
| 回流轨道间距（同侧多条） | 每条 **≥ 28px** 错峰 | 多条同侧回流线各占一条轨道，不能挤同一通道 |
| 字号下限 | 节点标题 **≥ 13px**、边标签 **≥ 11.5px** | **禁止为适配 PRD 列宽缩字号**——画布可以大，阅读时用缩放看 |

**④ 零遮挡的保障机制（三道闸，缺一不可）：**

> **第一道：几何约束（设计时）。** 按 ③ 的表格摆位。**先确定所有标签文字与长度，再据此分配节点间距和轨道数**——不是摆完节点再想办法塞标签。
>
> **第二道：自动体检 + 修复环（必须跑，直到通过为止）。** 初始化后调用几何审计（见下方代码），检测四类问题：**标签压节点、标签互相重叠、连线穿非起止节点、连线穿其他标签**，外加**画布越界**。审计不过就按下面的顺序修，改完**重新审计**，循环到 `ok:true` 才允许交付：
>
> | 优先级 | 修法 | 适用 |
> |---|---|---|
> | 1 | **扩大画布**（改 canvas 的 width/height，同步 SVG 的 `viewBox`/尺寸） | 内容越界、整体拥挤——首选，代价最小 |
> | 2 | **加大间距**（同排水平 / 上下垂直间距按 ③ 的上浮） | 标签压节点、标签重叠 |
> | 3 | **重排路线或加轨道**（给同侧回流线分不同 `bend`，把拥挤通道的线挪到外侧） | 连线穿节点、连线穿标签 |
> | 4 | **拆分组**（一个画布拆成两个 `.chart-container`，各自带标题） | 前三条都解决不了的大规模交叉——**此时要在图注里说明拆分逻辑** |
>
> **禁止的"修复"**：缩小字号、把标签压到节点上、删掉导致遮挡的分支、用文字背景色盖住遮挡痕迹（`background:white` 只能用于标签自身的白底矩形，不能当作遮挡的遮羞布）。
>
> **第三道：导出前拦截（机制保证）。** 导出按钮点击时**先审计，`ok:false` 就 `preventDefault` 并弹出具体问题列表**，不允许带着遮挡出图。这样即使前面两道漏了，也不会把有问题的图交给评审。

```js
// 几何审计：canvas 内所有 .flow-node / .edge-label / .flow-edge 做两两包围盒 + 路径采样检测
function auditFlow(canvas){
  const r = el => { const b = el.getBoundingClientRect(), c = canvas.getBoundingClientRect();
                    return { x:b.x-c.x, y:b.y-c.y, w:b.width, h:b.height, id: el.id || el.dataset.for || el.dataset.edge }; };
  const nodes  = [...canvas.querySelectorAll('.flow-node')].map(r);
  const labels = [...canvas.querySelectorAll('.edge-label, .edge-label-bg')].map(r);
  const edges  = [...canvas.querySelectorAll('.flow-edge')];
  const errs = [];
  const hit = (a,b,pad=2) => a.x-pad < b.x+b.w && a.x+a.w+pad > b.x && a.y-pad < b.y+b.h && a.y+a.h+pad > b.y;
  // ① 标签压节点 ② 标签互相重叠
  labels.forEach(l => { nodes.forEach(n => { if(hit(l,n,0)) errs.push('标签压节点：'+l.id+' → '+n.id); });
                        labels.forEach(o => { if(l!==o && hit(l,o,0)) errs.push('标签重叠：'+l.id+' / '+o.id); }); });
  // ③ 连线穿非起止节点 / 其他标签 ④ 越界
  const cw = canvas.clientWidth, ch = canvas.clientHeight;
  nodes.concat(labels).forEach(n => { if(n.x<0||n.y<0||n.x+n.w>cw||n.y+n.h>ch) errs.push('画布越界：'+n.id); });
  edges.forEach(e => { const L=e.getTotalLength(), m=e.getScreenCTM(); if(!m) return;
    const others = nodes.concat(labels).filter(b => b.id!==e.dataset.from && b.id!==e.dataset.to && b.id!==e.dataset.edge);
    for(let p=0;p<=L;p+=2){ const pt=e.getPointAtLength(p).matrixTransform(m), c=canvas.getBoundingClientRect();
      const q={x:pt.x-c.x, y:pt.y-c.y};
      others.forEach(b => { if(q.x>b.x-1&&q.x<b.x+b.w+1&&q.y>b.y-1&&q.y<b.y+b.h+1) errs.push('连线遮挡：'+e.dataset.edge+' / '+b.id); }); } });
  return { ok: errs.length===0, errors: [...new Set(errs)] };
}
// 导出按钮拦截（与 §4.5 的捕获阶段配合，服务导出前先过这一关）
function guardExport(){ const c=document.querySelector('.chart-container'); const a=auditFlow(c);
  if(!a.ok){ alert('布局检查未通过，请先修复：\n'+a.errors.join('\n')); return false; } return true; }
```

> **自动扩画布（推荐实现）：** 节点摆好后不用手算画布尺寸——用 `Math.max(...所有节点/标签的 right/bottom) + 30` 反推 canvas 的 width/height，同步写 `viewBox`，**让画布去适应内容，而不是让内容挤进固定画布**。这样"越界"这一类问题从根上消失。

**⑤ 箭头绘制（关键实现约束）：**
- **禁止手写死坐标画线。** 连线关系用数据驱动，JS 动态计算：

```js
// 每条边：from/to = 节点 id；label = 触发动作/条件；fromSide/toSide = 锚点方位
// bend = 同侧轨道外扩距离（多条同侧边用不同 bend 错峰）；fromOffset/toOffset = 锚点沿边平移，防同点多线重叠
// labelT = 标签在折线总长上的比例位置（默认取最长一段的中点）
const EDGES = [
  { from:'node-entry',  to:'node-scan',   label:'点击 开始扫描', fromSide:'right', toSide:'left' },
  { from:'node-entry',  to:'node-history',label:'非首次使用',        fromSide:'bottom', toSide:'top'  },
  { from:'node-report', to:'node-entry',  label:'点「返回」',        fromSide:'top', toSide:'top', bend:130, toOffset:-25 },
];
```
- **连线必须是直角折线（Manhattan 路由），禁止贝塞尔曲线/斜线**（踩坑记录：曲线在长回环、多分支时相互交叉压节点，评审看不清）。逐段只能水平或垂直，按出/入方位路由：
  - 横出横入（right→left 等）：同 y 直连；不同 y 走中线 Z 形（`midX = (x1+x2)/2` 处两个直角）
  - 横出竖入 / 竖出横入：一个直角拐点（`(x2,y1)` / `(x1,y2)`）
  - 竖出竖入对穿（bottom→top）：同 x 直连；不同 x 走中线 Z 形
  - **同侧对（top→top / bottom→bottom，典型是"返回/重答"长回环）：走"轨道"** —— `rail = 端点外侧 bend px` 的水平横杆，多条同侧边用不同 `bend` 错峰，互不交叉且不越出画布
- JS 在 load 后读节点 `getBoundingClientRect()`（相对画布、除以当前缩放系数）取锚点 → 生成途经点数组 → 拼 `M/L` 折线 path + `marker-end` 三角箭头；`resize` 与 iframe load 后 `setTimeout` 兜底重算
- 标签放**最长一段的中点**（白底 `<rect>`+`<text>`，避免压线；密集处用 `labelT` 挪位）；分支从同一节点引出多条边，每条各带条件标签
- 节点/边一旦增删，只改 DOM 节点与 `EDGES` 数组，连线自动重算——不存在改布局后箭头错位的问题
- 交付前用无头浏览器验证：全部连线仅含水平或垂直段，且无越界、无交叉压节点

**⑥ 状态机说明（必做）：**
- **同一界面的不同状态拆成独立节点**（如「功能首页·首次使用」vs「功能首页·非首次使用」、「确认提交」vs「提交成功」），节点标签注明状态，不允许一个节点糊多个状态
- 边上的 label 写「触发动作＋条件」（如「点击确认上传」「上传成功后自动」「额度=0 时」），条件分支必须每条边都有标签
- 画布角落放一个「状态机图例」块（`.state-legend`）：列出关键对象的完整状态流转链（如 `分析任务：待上传 → 上传中 → 等待分析 → 已完成/失败`），状态名称、颜色与 PRD 状态定义及原型状态标签一致。**图例块本身也要进审计范围**，不能被连线穿过

**⑦ 内容禁令：** 节点标签、箭头标签、状态图例全部用产品语言，**不出现任何技术接口表述**（同 §2.3.1 ③）。

**⑧ 导出与自检（自检不过不许交付）：**
- 按 §4.5 同一套规范接入本地导出服务：`<script src="../../scripts/prototype-export-client.js?v=YYYYMMDD-screenflow"></script>` + `.export-btn` 按钮，Playwright 对 `.chart-container`（即整张画布）整元素截图 → `[需求名]/流程图截图/`；**不允许裸 `html-to-image`**，降级兜底同 §4.5 ②
- 产出后逐项自检，**任一项不过先修再交**：
  - **a) 遮挡与越界（硬指标）**：跑 ④ 的 `auditFlow()`，`ok:true`；在 100% 缩放下人眼看一遍，确认无标签压线压节点、无越界被裁。
  - **b) 覆盖完整**：节点覆盖 PRD 详细方案中的全部核心界面及其状态变体。
  - **c) 边与描述对应**：每条箭头与元素表交互说明列的「操作 → 结果」逐条对应，无缺边、无多边。
  - **d) 状态一致**：状态机图例与 PRD 状态定义及原型状态标签一致。
  - **e) 视觉统一**：主色与 PRD `--pm-accent`、业务流程图一致（§4.3 ② 第 6、7 条同一套判据）。
  - **f) 导出走服务**：导出按钮能出整图，且遮挡未通过时被拦截（④ 第三道闸）。
  - **g) PRD 内复核**：嵌进 PRD 的 iframe 里再看一遍——**iframe 内不遮挡才算通过**；放不下就调大 iframe 高度，不压扁。

### 4.7 时序图（研发/测试向 · PRD 内文本章节 · 可裁剪）

> **前置判断：** 对应 PRD「八、时序图」章节（**位于「数据埋点」之后、上线计划/附录之前，即正文最后**），按需裁剪（见 2.2 / 1.3.1）。**受众是研发与测试**——研发照文本写逻辑、测试照文本写用例。无复杂端侧编排的简单需求（无语音/流式/多端协同/复杂动效状态机）→ 整章跳过。

**① 形态（极度重要）：Mermaid 源码文本，不渲染成图**
- 本章内容是**可复制的 Mermaid 源码文本块**（`<pre class="seq-code">` 等宽深色代码块），**不做 Mermaid 渲染、不出图片、不用 iframe**——渲染图研发/测试不好复用；源码文本可直接读、可整段复制到任意支持 Mermaid 的工具二次使用（踩坑记录：首版做成渲染图被打回）
- 每个代码块右上角一个「📋 复制源码」按钮（`navigator.clipboard` 优先、选区 `execCommand` 兜底）
- `<pre>` 不在 §2.7 编辑模块的可编辑选择器内，源码不会被误编辑，符合预期

**② 固定格式（两图为基本盘，可按需增减）：**
- 章首一句话说明本节构成与用途（1 张端侧总时序 + N 张关键对象状态图，给研发/测试直接复制使用）
- **图 1 · 端侧互动编排总时序**：`sequenceDiagram`，泳道按当前需求实际参与方设置（如 用户 / 端 / Cocos / 服务端），覆盖从进入页面到最终产物的完整编排：初始化、资源播放顺序、录音/输入开关时机、请求与返回、alt/loop 分支、收尾跳转
- **图 2 · 关键对象状态图**：`stateDiagram-v2`，对核心展示对象（如角色动效、任务状态）画完整状态流转
- 每个代码块下方附「**说明**」要点列表：列出图内不展开的约定（如末帧延续、重试进入顺序）与未纳入项

**③ 书写规范：**
- **动作名/资源名直接复用真实资源目录名**，不做二次命名（如 `出现-打招呼-介绍`、`倾听循环`）
- 关键时序约束用 `Note` 标注（如「control 先返回也要等 done 且播报完成后再提交新 control 推进状态」这类门控规则）
- 全局异常处理用图末 `Note over` 统一标注（网络异常重试、无识别文本补录等），口径与详细方案【边界说明】一致
- **技术字段豁免**：本章允许出现接口/字段/事件名（如 `voicechat/stream`、`nextStage`、`audio_chunk`）——§2.3.1 的"禁技术接口表述"只约束详细方案功能节，时序图本就是给研发/测试看的
- 源码虽不在 PRD 内渲染，交付前仍须在支持 Mermaid 的环境验证一遍**无 Syntax error**（语法注意事项同 §4.3），保证研发复制即可用
- 参考本工作流 §4.7 的结构生成时序图章节，并在交付前验证 Mermaid 源码可直接复用

**④ 一致性自检：** 时序图的分支与推进条件必须与详细方案【功能逻辑】【边界说明】口径一致（异常处理、重试规则、次数限制等）——两处冲突时**先对齐再交付**。

---

## 步骤五：交付与评审

### 5.1 交付格式

| 产出物 | 生成格式 | 交付方式 |
|--------|----------|----------|
| **PRD文档** | HTML (.html) | 钉钉/Word 用「一键复制全文」；飞书要求并排时用「同步到飞书」生成原生分栏私有文档（§2.10） |
| **原型** | HTML (.html) | 已内嵌在PRD的iframe中；也可单独提供文件 |
| **业务流程图** | HTML (.html) | 已内嵌在PRD的iframe中；也可单独提供文件；图块带「复制/编辑 Mermaid 源码」，源码可粘贴进飞书「文本绘图」小组件 |
| **交互流程图** | HTML (.html) | 已内嵌在PRD「五、交互流程图」章节iframe中；可经本地导出服务导出整张PNG |
| **时序图** | PRD 内文本章节 | Mermaid 源码代码块 + 一键复制按钮（「八、时序图」，正文最后）；研发/测试直接复制源码使用，不渲染成图 |

> **交付前必做：** 跑一次 `validate_prd.py`（见 §5.2），并在回复里如实报告结果——**不要把"脚本没跑"说成"已校验"**，也不要把脚本通过说成"全文人工复核完毕"。

> **交付到钉钉的方式：**
> 在浏览器中打开 PRD HTML 文件，对需要的部分用截图工具（Mac: `Cmd+Ctrl+Shift+4`）截图，然后直接 `Cmd+V` 粘贴到钉钉文档。

### 5.2 PRD最终检查清单

> **第一步：先跑机械校验，红了先修（不要靠肉眼）。**
> ```sh
> python3 scripts/validate_prd.py [需求名/需求文档/需求名-PRD.html]
> # Windows 上没有 python3 命令，用官方启动器：
> # py -3 scripts\validate_prd.py …
> # 项目还没装过 skill 时，直接用 skill 目录里的那份：
> # python3 .agents/skills/edu-pm-workflow/assets/scripts/validate_prd.py …
> ```
> 不带参数会自动扫描当前目录下所有 `*-PRD.html`。它查的是**机械可判定**的部分：核心章节是否存在、项目信息/版本记录是否分开、有无独立异常章节、章节编号连续性、各固定表的表头与列数、项目信息是否双列、详细方案是否为「h3/h4 + section.fn」分节结构（用了废弃的四列 scheme-table 会直接报错）、每个 `section.fn` 是否带 `data-preview`、四个必出块（需求描述/流程说明/界面原型/页面元素）是否齐全、块标题是否为不带【】的 h5、流程说明是否真的嵌了图（iframe/img）或给出了分步文字、【界面原型】是否有内容、描述是否用 `.desc-block`（含 `<br>` 硬换行检测）、【页面元素】是否为固定五列表（元素名称/类型/长度范围/元素说明/交互说明）、是否残留独立【交互说明】块、是否含像素尺寸、弹层是否登记命名且交互引用是否带名、术语/角色表表头、埋点 snake_case 与六列、`#prdContent` 内是否有正文 `<style>`、需求目标表头。
> **脚本通过 ≠ 合格**——视觉与内容质量仍需按下面的清单人工过；但**脚本不过就一定不合格**，先修到绿再往下走。

交付前确认（标 ★ 为核心骨架，始终检查；其余仅在该章节本次保留时检查）：
- [ ] ★ **校验脚本通过**（见上方命令），无 FAIL 项
- [ ] ★ 保留的章节按 2.2 顺序自上而下排列，编号连续无跳号
- [ ] ★ 本次省略的章节已在需求确认阶段告知用户并获认可（1.3.1）
- [ ] ★ 项目信息与版本记录是**两张独立表**，表头文案与列数与 §2.2 ③ 一致（没有被改名或增删列）
- [ ] ★ 需求目标写的是**用户结果+可衡量口径**，不是"完成开发/新增入口/跑通并验证"；没有真实基线的数字写「待基线确认」而非编造（§2.2 ④ 正反对照）
- [ ] ★ 全文没有独立的「异常与边界」章节；边界情况都在对应功能的【边界说明】里
- [ ] ★ **范围块存在且标题编号正确**：「本期范围」与「本期不做什么 / 暂不展开」分别是 `h3 3.1` / `h3 3.2`，条目仍是列表；术语/角色/整体流程/全局说明编号为 3.3–3.6（按需省略时连续顺延），步骤一确认的"不做"已落地（§2.2 ⑤）
- [ ] ★ **详细方案一节 = 一个界面或一个状态变体**（`section.fn`），不是把多个界面塞进一节（§2.2 ⑦）
- [ ] ★ 功能节按 §2.3.1 组织：**四个必出块齐全**（需求描述/流程说明/界面原型/页面元素），块标题为 h5 且不带【】；【流程说明】默认是**实际渲染的图**（iframe 嵌入 flow HTML），不是文字步骤或占位说明（确实画不出图时在同一块内改用分步文字）；【界面原型】与【页面元素】**用 `table.pe-split` 并排成一行**（原型列 33.33%、元素表列 66.67%，不再上下堆叠）；【页面元素】**每节必出**且为固定五列表（元素名称/类型/长度范围/元素说明/交互说明），交互写进最后一列、不再单设【交互说明】块；「页面级交互」不作为元素表行，确需保留时写在表格下方独立段落（`页面级交互：…`）；默认值、内容形态、补充信息都并入「元素说明」，空格子留空不写「无」；不写像素尺寸（有 UI 以 UI 为准）；每个弹层单独登记且名称以「弹层」结尾，交互中每次提及弹层都带登记名（无裸写"弹层"）；按需块逐条对照判定条件（**离了本页就不成立才写**），跨页共享规则已上提到需求概述的全局说明而非每页抄一遍；**每条独立成列表项（无多编号挤成一段）**；无"同上""详见 x.x"这类指代；全文**无任何技术接口表述**
- [ ] ★ 结尾有「待后续确认的产品口径」清单，全篇的"待确认"都已归集（§2.2 ⑧）
- [ ] ★ 详细方案为「h3 一级模块 + h4 二级功能 + section.fn」分节结构（无废弃的四列 scheme-table），每个 `section.fn` 都带 `data-preview`
- [ ] ★ 每个功能节的【界面原型】有内容（高清截图或 iframe 均可；iframe 无双边框白边，截图带真实 width/height）；【流程说明】流程图内的节点覆盖页面元素表的每个分支与结果
- [ ] ★ 原型中所有文案/数据/状态 与 PRD 对应功能节页面元素表、需求描述完全一致（已通过 3.6 自查）
- [ ] ★ 「📋 一键复制全文」实测：原型 iframe 已变成图片（或服务未启动时**如实提示**「原型图缺失」，不是静默丢图）——见 §2.8；**飞书交付另点「同步到飞书」**，回读确认 33/67 Grid、独立图片在左栏、五列元素表在右栏、默认不公开，见 §2.10
- [ ] ★ 通用复制产物中「界面原型+页面元素」合并成一张无嵌套扁平表（仅用于钉钉/Word）；**飞书不接收该路径作为并排验收**
- [ ] ★ 粘出去的图**放大到 1000px 以上**再看一眼是否清晰——按文档里的默认显示尺寸（约 335px）看，任何分辨率都一样，糊不糊在这个尺寸下根本看不出来。见 §2.8 ⑤
- [ ] ★ **双栏预览默认是关闭的**：PRD 打开时正文占满、右侧面板不出现；点「双栏预览」才展开、按钮文案变成「收起预览」；再点收起后 iframe 不再后台加载——见 §2.6
- [ ] ★ 双栏预览的 `－/百分比/＋/适配` 可用：放大后 `.device-shell` 出滚动条、「适配」能回正、切页后缩放模式保持——见 §2.6 ⑨
- [ ] ★ **撤销/重做实测一轮**（§2.7 ⑤）：改一段文字、增一行、删一行、删一张表、拖一次列宽，各按 `⌘Z`/`Ctrl+Z` 逐步撤回都能复原（删掉的行/表回来后按钮和手柄仍可用），再 `⌘⇧Z`/`Ctrl+Y` 逐步重做；撤销后新改一处、确认重做失效；保存后重新打开正常
- [ ] ★ 文档级 `<style>` 在 `#prdContent` 内、主色只由 `--pm-accent` 一处驱动（§2.5 ②③）
- [ ] ★ **三处主色一致**：PRD `--pm-accent`、业务流程图、交互流程图用的是同一个主色（§4.3 ② 第 7 条）
- [ ] （若保留业务流程图）**无文字遮挡、无画布越界、连线为直角折线**、渲染无 Syntax error，且已在 100% 缩放下和 PRD iframe 内各看一遍（§4.3 ②③）；若省略则确认未残留空的流程图 iframe
- [ ] （若保留时序图）为**源码文本块**（非渲染图）且复制按钮可用、源码经 Mermaid 环境验证无 Syntax error、分支与推进条件与详细方案【功能逻辑】/【边界说明】口径一致、技术字段仅出现在本章（§4.7 自检）
- [ ] （若保留交互流程图）`auditFlow()` 返回 `ok:true`（无标签压节点 / 无标签重叠 / 连线不穿非起止节点 / 无越界）、节点覆盖全部核心界面与状态变体、箭头标签与元素表交互说明列逐条对应、状态机图例齐全、导出走本地服务且遮挡未过时被拦截——§4.6 ④⑧
- [ ] （若保留数据埋点）埋点名为可理解的 snake_case、曝光/点击/结果分开、参数与参数值沿用埋点字典（无字典处写「待确认」而非猜字段）
- [ ] （若保留上线计划）排期/灰度策略已写明

### 5.3 迭代更新规则（极度重要）

> **铁律：每次用户新增或修改需求时，不能只更新直接提到的那一处。必须遍历整份 PRD 文档以及关联的原型、流程图，把所有相关位置都同步更新。**

**Why：** PRD 是多处交叉引用的结构，漏改一处就会让文档前后不一致、失去权威性。用户曾反馈过只更新"五-2详细方案"的模块却忘了同步"三、需求概述"的功能清单表，导致文档失真。

**每次变更后必须遍历的位置清单**：

| # | 位置 | 判断是否需更新 |
|---|------|----------------|
| 1 | 📝 版本记录表 | 新增一行 + 更新文档头部版本号（必做） |
| 2 | 一、需求背景 | 是否影响业务视角、覆盖产品、用户洞察 |
| 3 | 二、需求目标 | 是否影响量化指标或目标项 |
| 4 | **三、需求概述** | ① 功能清单表：新增模块**必须加行**，功能调整必须改描述；② **范围块**：范围或"不做"清单变化必须改；③ **跨页共享规则表**：规则数值/口径变化只改这里（详§2.3.1 ③） |
| 4.1 | **跨页共享规则的引用方** | 规则表改了 → 检查详细方案里引用它的各功能节是否仍成立（引用文字不需改，但要确认没有节里又抄了一份旧值） |
| 5 | 四、业务流程图 + 各功能节【流程说明】 | 新增流程节点、分支、状态流转 → 同步 `[需求名]-flow.html` 与该功能节的 `[需求名]-flow-<编号>.html`，两处口径一致 |
| 6 | 五、交互流程图（screenflow.html） | 新增/删除界面或状态变体 → 补/删 `.flow-node` 节点与 `EDGES` 边；跳转关系变化 → 改箭头与触发标签；状态定义变化 → 同步状态机图例；**改动后必须重跑 `auditFlow()`，`ok:true` 才算改完**（见 §4.6 ④） |
| 7 | 六、详细方案（用户端 / 管理端 / 其他端，按当前需求实际存在的端组织） | 功能落地描述；不存在的端不要硬写；功能节保持 §2.3.1 分块结构；**新增界面 → 新增一个 h4 + `section.fn`**（一节 = 一个界面，见 §2.2 ⑦），并补对应流程说明的流程图 HTML |
| 8 | 详细方案 ·【边界说明】 | 是否引入新的空态/极值/权限/异常场景 → 补进对应功能的【边界说明】（**不新起独立章节**），并与时序图异常 Note 口径一致 |
| 9 | 端侧联动与权限边界 | 若涉及多端、后台、运营台或审核台，检查是否需要同步 |
| 10 | 七、数据埋点 | 是否需要新埋点事件 |
| 11 | 八、时序图（PRD 内源码文本块） | 编排顺序/分支/推进条件/异常口径变化 → 同步总时序源码；新增关键对象或状态 → 补状态图源码（见 §4.7） |
| 12 | 上线计划（若存在） | 是否影响排期或灰度策略 |
| 13 | 附录（若存在） | 是否新增决策项、是否影响文案风格 |
| 14 | 原型文件（.html） | 新增页面 + 更新 `pages` 数组 + **逐页检查文案/数据/状态是否与 PRD 描述一致（参照 3.6 节）** |
| 15 | PRD 双栏预览下拉项 + 滚动联动 + 复制出图 | 新增页的 `CATALOG` 项 / `#pageSelect` option，并给详细方案对应 `section.fn` 补 `data-preview=<value>`（见 2.6 ⑧ scroll-spy）；**并确认该页能被 `/api/snapshot` 取到图**（起服务后点一次「一键复制全文」，看 toast 有没有报"生成失败"），否则复制出去会缺这张原型（见 §2.8） |
| 16 | PRD 的页面映射（如 `pageAliases`、端侧页面集合、预览状态） | 新增页或删除端侧时需同步 |
| 17 | 正文末尾「待后续确认的产品口径」清单 | 本次新产生的"待确认"要加进去；本次已确认关闭的条目改为「已确认：xxx」（不删除） |
| 18 | 交付前 | 重跑 `validate_prd.py`（§5.2），确认改动没有打破表头/分块/data-preview/编号连续性 |

> **裁剪章节的处理：** 上表第 4/4.1/5/6/10/11/12/13 项对应的章节可能在初稿时已按 2.2 裁掉。遍历到这些位置时：
> - 该章节**当前存在** → 按上表正常同步。
> - 该章节**当前不存在，但本次变更触及了它**（如小需求升级后新增了流程分支、引入了新异常或新埋点）→ **需补回该章节**：先按 1.3.1 的方式告知用户"本次需补回 X 章节，原因…"，确认后补写，并按 2.2 顺序插回正确位置、重排编号。
> - 该章节不存在且本次也不触及 → 跳过。

**反向规则**：对原型 / 流程图的独立变更，同样要反向检查 PRD 各位置是否需要跟着改。

**交付声明**：迭代完成后，在对用户的回复中明确列出"本次同步更新了哪些位置"（含新增/省略/补回的章节），让用户能快速复核。

### 5.4 评审与迭代

1. 用户评审PRD内容，提出修改意见
2. 根据反馈迭代修改
3. 最终确认后归档到 `[需求名]/需求文档/` 目录

---

## 步骤六：上下文交接（会话续接）

> 需求沟通 + PRD 撰写往往跨越多轮对话。当上下文即将耗尽时，必须将关键状态持久化，确保新会话能无缝衔接。

### 6.1 触发时机

以下任一情况出现时，**主动**执行交接流程：

- 系统出现上下文压缩提醒（消息被自动摘要/截断）
- 用户说"开新窗口""换个会话""继续聊"等意图
- AI 判断当前会话剩余空间不足以完成下一步骤

**触发后立即提醒用户**：
> 上下文快满了，我先生成交接文件，你开新窗口后发一句话就能恢复。

### 6.2 交接前：更新沟通记录

在生成交接文件之前，先把**本次会话中所有未记录的沟通内容**追加到 `[需求名]/沟通记录.md`（沟通记录随需求存放在其顶层目录内），确保下个会话能读到完整历史。

### 6.3 生成交接文件

保存到固定路径：**`PM工作流/.handoff/[需求名]-handoff.md`**

文件结构：

```markdown
# [需求名] · 会话交接摘要

> 生成时间：YYYY-MM-DD HH:mm
> 上一会话阶段：[需求采集 / PRD撰写 / 评审迭代]

## 一、当前进度

| 状态 | 事项 |
|------|------|
| ✅ 已完成 | xxx |
| 🔄 进行中 | xxx |
| ⬚ 待开始 | xxx |

## 二、已对齐的关键决策

（从沟通记录中提取完整决策表，保持 | 决策项 | 结论 | 格式）

## 三、已产出文件

| 产出物 | 路径 | 状态 |
|--------|------|------|
| PRD | [需求名]/需求文档/xxx-PRD.html | 初稿完成 / 待修改 |
| 原型 | [需求名]/原型/xxx-prototype.html | 已完成 |
| 流程图 | [需求名]/流程图/xxx-flow.html | 已完成 |
| 沟通记录 | [需求名]/沟通记录.md | 已更新至第N轮 |

## 四、未解决问题 / 待确认项

- [ ] 问题1
- [ ] 问题2

## 五、下一步行动

新会话应该从 [步骤X：具体描述] 继续。

## 六、关键上下文片段

（记录无法从文件推导出的重要信息：用户原话中的偏好、语气要求、否决过的方案、特殊约束等）
```

### 6.4 生成恢复指令

交接文件末尾**必须**附带一段用户可直接复制到新窗口的恢复指令：

```markdown
---

## 🔄 新窗口恢复指令（复制以下内容到新会话）

请读取以下文件恢复上下文，然后继续工作：
1. @.handoff/[需求名]-handoff.md （交接摘要，优先读）
2. @[需求名]/沟通记录.md （完整沟通历史）
3. @.agents/workflows/edu-pm-prd.md （工作流规范）
4. @[需求名]/需求文档/[需求名]-PRD.html （如已产出）

读完后从「[具体步骤描述]」继续，不需要重新确认已对齐的决策。
```

### 6.5 新会话恢复流程

新会话收到恢复指令后，按以下顺序操作：

1. **读取交接文件** → 快速掌握进度、决策、文件状态
2. **读取沟通记录** → 了解完整沟通上下文
3. **读取工作流规范** → 确保产出格式一致
4. **读取已有产出物**（如有）→ 了解当前文件内容
5. **向用户确认** → 简要复述当前状态，确认从哪里继续
6. **继续工作** → 无需重复已对齐的决策

---

## 目录结构

> **核心原则：产物按「需求名」分文件夹。** 每个需求一个顶层目录，自己的需求文档/原型/流程图/截图等都收纳其中；`scripts/`、两个启动入口（`启动原型导出服务.command` / `.bat`）、`.handoff/`、`.pm-workflow/`、`关键点.md`、`.mcp.json`、`.agents/` 为所有需求**共享**，留在项目根目录。

```
PM工作流/
├── [需求名]/                       # ← 顶层 = 需求名，每个需求一个独立目录
│   ├── 需求文档/
│   │   └── [需求名]-PRD.html       # ← 输出格式为 HTML，非 Markdown
│   ├── 原型/
│   │   ├── [需求名]-prototype.html # HTML 交互原型（主交付物，始终产出）
│   │   └── [需求名].pen            # Pencil 设计源文件（可选，高保真模式）
│   ├── 流程图/
│   │   ├── [需求名]-flow.html        # 整体业务流程图（按需；时序图为 PRD 内文本章节，不落此处）
│   │   ├── [需求名]-flow-6.1.1.html  # 各功能节【流程说明】的流程图（每个二级功能一个，按需，见 §4.1）
│   │   └── [需求名]-screenflow.html  # 交互流程图·界面跳转链路整图（按需，见 §4.6）
│   ├── 原型截图/                    # 该需求导出的原型截图
│   │   └── [页面名].png            # HTML 导出或 Pencil 导出的 PNG
│   ├── 验收清单/                    # 用到时才建（见 edu-pm-acceptance）
│   ├── 数据分析/                    # 用到时才建（见 edu-pm-data-analysis）
│   ├── 需求挖掘/                    # 用到时才建（见 edu-pm-demand）
│   └── 沟通记录.md                  # 该需求沟通全记录（跨会话持久化）
│
├── （另一个需求名）/                 # 结构同上，与上面互不混放
│
├── scripts/                        # 【共享】辅助脚本和导出服务
│   ├── pencil-draw-prompt.md       # Pencil 绘图 Prompt 模板（参考用）
│   ├── start_service.py            # 服务入口：--check / --serve / --doctor
│   ├── pm_bootstrap.py             # 解释器探测、运行环境准备、浏览器引擎探测
│   ├── pm_runtime.py               # 项目标识与端口推导、配置读写、健康检查
│   ├── prototype_server.py         # Playwright 真实渲染 PNG 导出服务（已支持嵌套目录）
│   ├── prototype_launcher.py       # 轻量 launcher，按需拉起完整服务
│   ├── pm_launchagent.py           # macOS 按需启动器的注册/卸载
│   ├── prototype-export-client.js  # 原型导出按钮客户端
│   ├── install_launcher.sh         # 装/卸 macOS 按需启动器（安装时已默认注册）
│   └── pm-runtime-config.js        # 自动生成：本项目服务地址（已 gitignore）
├── 启动原型导出服务.command           # 【共享】macOS 手动启动（通常不用，点导出会自动起）
├── 启动原型导出服务.bat               # 【共享】Windows 双击启动，保持窗口开着
├── .handoff/                       # 【共享】会话交接文件（上下文续接用）
│   └── [需求名]-handoff.md
├── .pm-workflow/                   # 【共享】运行配置与安装清单（已 gitignore）
├── 关键点.md                        # 【共享】工作流版本迭代记录
├── .mcp.json                       # 【共享】Pencil MCP 连接配置（可选）
├── .agents/workflows/              # 【共享】工作流定义
│   ├── edu-pm-prd.md               # 主工作流：需求→PRD→原型→流程图
│   ├── edu-pm-demand.md            # 需求挖掘与分析工作流
│   ├── edu-pm-acceptance.md        # 功能验收清单工作流
│   └── edu-pm-data-analysis.md     # 数据分析报告工作流
│
└── （skill 本体，随 GitLab 分发）    # 【共享】assets/templates、assets/scripts
    ├── assets/templates/prd-content.html   # PRD 正文骨架（安装时装到项目 scripts/prd-content.html；写 PRD 先复制它，见 §2.2）
    └── assets/scripts/validate_prd.py      # PRD 格式校验（安装时装到项目 scripts/validate_prd.py；交付前必跑，见 §5.2）
```
