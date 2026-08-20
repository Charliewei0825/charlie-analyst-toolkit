# Charlie · Analyst Toolkit

分析师研究八模式工具包：访谈提纲 / 全覆盖观点汇总 / 研报 PPTX / 单篇深度转述 / 会议纪要 / 猹狸百科 / Patient Flow / 券商生物医药DCF模型对比。

## 八模式

| 模式 | 你需要什么 | 输出 |
|------|-----------|------|
| **A · 访谈提纲** | 跟分析师/管理层/KOL开会时要问什么 | 手持问题清单（三组件：背景、双语Q&A、缺口矩阵） + PDF |
| **B · 全覆盖观点汇总** | 理解一个分析师的全部覆盖观点——哪些 top pick、观点怎么变的、beat了什么miss了什么、未来6个月催化剂有哪些 | 全景文档（7 个固定板块：分析师画像、覆盖矩阵、逐家详解、观点变化、Beat/Miss记分卡、催化剂日历、模式分析） + PDF |
| **C · 研报 PPTX** | 基于目标公司研报 PDF 和参考模版，生成结构化公司深度 slides | 32-41 页 PPTX + Markdown 文字底稿 + 图片建议清单。7 大板块（行业/公司基本情况/核心业务分析/竞争分析/其他/财务及盈利预测/估值分析），格式严格匹配参考模版（字体/字号/加粗/表格/对齐） |
| **D · 单篇深度转述** | 领导不想读英文，把一篇卖方研报转成结构化中文摘要 | 结构化中文 Markdown（8-10 板块：元信息、一句话总结、背景、科学底层、证据链、竞争格局、报告定位、数据卡片）+ 可选 PDF |
| **E · 会议纪要** | 有一段访谈逐字稿（语音转文字，英文或中文），需要整理成标准格式的 Word 人工纪要 | 中文逐字稿 Markdown + Word 人工纪要（楷体 12pt，标题、Key Takeaway、Q&A 三部分）+ AI 纪要对标分析（如提供 AI 纪要） |
| **F · 猹狸百科** | 刚入行的医药 intern 需要快速学习公司/赛道/术语/估值/财报基础 | HTML 学习报告（Inter 字体、浅米底、slate navy accent）+ 可选 Markdown |
| **G · Patient Flow** | 从美国临床指南建立疾病特异的医生决策路径，并在主流程后叠加可核验的患者规模/治疗渗透率 | 独立任务文件夹：Patient Flow Markdown + 16:9 PNG + evidence/；按需增加真正可编辑的矢量PPTX |
| **H · 券商生物医药DCF模型对比** | 比较两家或多家券商对同一家创新药公司的Excel模型 | 三表XLSX：分子对比、适应症明细、估值拆分；含PoS、Peak Sales、Royalty、预测边界、DCF链接和原表定位 |

## 快速开始

```bash
git clone https://github.com/Charliewei0825/charlie-analyst-toolkit.git
cd charlie-analyst-toolkit
```

### 安装依赖

```bash
brew install pandoc poppler          # MD→HTML + PDF 文字提取
pip install python-pptx              # 模式 C: PPTX 生成
# 需已安装 Google Chrome（HTML→PDF）
```

### 注册为 Skill

**Claude Code：**

```bash
mkdir -p ~/.claude/skills/charlie-analyst-toolkit
cp -r . ~/.claude/skills/charlie-analyst-toolkit/
```

在 Claude Code 中输入 `/charlie-analyst-toolkit` 加载全部规范。

**Codex CLI：**

```bash
mkdir -p ~/.agents/skills/charlie-analyst-toolkit
cp -r . ~/.agents/skills/charlie-analyst-toolkit/
```

在 Codex 中输入 `$charlie-analyst-toolkit` 或直接描述任务（Codex 根据 description 自动匹配）。联网搜索 Codex 自带 `web_search`，无需额外配 MCP。

### 生成第一份文档

```bash
# 模式 A：访谈提纲
cp template.md my-interview.md
./pdf-pipeline.sh my-interview.md

# 模式 B：全覆盖观点汇总
cp template-summary.md my-coverage-summary.md
./pdf-pipeline.sh my-coverage-summary.md

# 模式 C：研报 PPTX
# 在 Claude Code 中输入：
# "帮我写一份 XX 公司的研报 PPT，参考这个模版 [模版路径]，研报在 [研报目录]"

# 模式 D：单篇深度转述
# 在 Claude Code 中直接拖入 PDF 或输入：
# "领导不想读英文，把这篇报告给他讲一遍 [PDF路径]"

# 模式 E：会议纪要
# 在 Claude Code 中输入：
# "帮我弄一份人工纪要，逐字稿在这里 [逐字稿路径]，参考纪要格式 [参考纪要路径]"

# 模式 G：Patient Flow
# 在 Codex 中输入：
# "按美国临床指南做 XX 病的 patient flow，先完成医生决策路径，再补美国渗透率"
# "用 Mode G 做 XX 病 patient flow，并给我可编辑的矢量PPTX"

# 模式 H：券商生物医药DCF模型对比
# 在 Codex 中输入：
# "用 Mode H 对比这两份券商Excel对同一家药企的成熟/在研资产、PoS、Peak Sales、Royalty和DCF，并标出原表位置"
```

Mode G的疾病原型路由、医生主流程、渗透率规则、MD/PNG/PPTX格式与QA已经完整包含在本仓库中。`patient-flow-creator`和`paper-search-pro`属于可选增强skill；未安装时仍可按仓库内SOP运行。各设备的PubMed/OpenAlex等API配置应保存在本机安全配置中，禁止提交到Git。

Mode H只使用用户指定的券商模型，沿最终目标价公式反向验证资产是否真正进入当前DCF。PoS、Royalty和经济权益分开处理；Peak modeled revenue固定解释为最高单年确认收入，而不是累计销售收入。

## 包里有什么

| 文件 | 用途 |
|------|------|
| `SOP.md` | **完整参考手册**：八模式全部细节、示例、故障排查 |
| `SKILL.md` | **操作摘要**：八模式核心流程、格式骨架、核对清单（Codex skill 入口） |
| `references/mode-g-patient-flow.md` | Mode G 医生决策、医学检索、渗透率与直接生图规范 |
| `references/mode-h-broker-dcf-comparison.md` | Mode H 券商模型公式追踪、资产/适应症口径、三表输出与QA规范 |
| `template.md` | 模式 A 骨架空模版（访谈提纲） |
| `template-summary.md` | 模式 B 骨架空模版（全覆盖观点汇总） |
| `style.css` | PDF 渲染样式（深蓝配色、中文字体） |
| `pdf-pipeline.sh` | 一行命令 Markdown → PDF |
| `checklist.md` | 提交前核对清单（模式 A/B/C/D） |
| `INSTALL.md` | 详细安装指南（含 Typora 主题配置） |

## 致谢

本工具的 PDF 批量提取流程集成了 [pdf-word-reader-zh](https://github.com/20041002liu-cloud/pdf-word-reader-zh)，用于结构化提取 PDF/DOCX 中的文本、表格和页码。

## 模式 A 输出格式

严格对标三组件结构：

1. **背景与预期**（`>` blockquote）→ 已知信息和期望答案
2. **双语提问**（英文粗体 + 中文紧随）→ 每个问题带关联缺口编号
3. **查缺补漏扫描表**（Gap-to-Question Matrix）→ 访谈后逐项评分

## 模式 B 输出格式

7 个固定板块，直接、朴实、具体的文风：

1. 分析师特征总结
2. 全覆盖矩阵（单表：评级/PT/现价/上涨空间/市值/Top Pick）
3. 按确信度排列的逐家详解（每家一张表）
4. 过去 12 个月重大观点变化（之前→触发事件→之后）
5. 超预期与低于预期记分卡（具体数字对比）
6. 6 个月催化剂日历（时间/公司/类型）
7. 覆盖模式分析

## 模式 C 输出格式

7 大板块 PPTX + Markdown 底稿，全程执行反修辞文风：

1. 行业（疾病/技术背景、市场规模、竞争格局全景、趋势总结）
2. 公司基本情况（公司概览、管线总表、平台/技术底层）
3. 核心业务分析（Lead 资产数据、试验设计、差异化对比、业务总结）
4. 竞争分析（竞品对比表、技术路径对比、赛道位置判断）
5. 其他（催化剂日历、投资风险、管理层/董事会）
6. 财务及盈利预测（EPS 对比、现金/融资、收入模型）
7. 估值分析（方法论对比、敏感性分析、Bull-Base-Bear 总结）

格式规范由用户提供的参考 PPTX 模版决定，不可凭记忆猜测。文风规则：直接、朴实、具体——禁止比喻、明喻、暗喻、排比、夸张。

## 模式 D 输出格式

单篇英文研报 → 结构化中文转述，8-10 个板块：

1. 报告元信息（标题/机构/作者/日期/评级/PT + 报告时vs当前股价）
2. 一句话总结（领导 10 秒理解主旨）
3-N. 按报告逻辑递进的核心内容（行业背景→科学底层→证据链→试验设计→竞争格局→估值）
N+1. 报告定位与局限（系列第几篇？没覆盖什么？）
最末. 关键数据卡片（股价/市值/评级/催化剂/核心假设参数，一页速查）

核心原则：不是翻译，是信息重建。补充暗默知、表格化对比数据、标注报告局限、原文化学术语保留英文。

## 模式 E 输出格式

原始逐字稿（语音转文字，通常英文或中文）→ Word 人工纪要 + 中文逐字稿 Markdown + AI 对标分析：

1. **格式校准**：先读取用户提供的参考纪要 docx，提取字体（楷体 12pt）、Key Takeaway 结构、Q&A 格式（Q 加粗/A 不加粗）
2. **逐字稿拆解**：识别讲话人、判断语音识别归因错误（提问者的话常被归入讲话人段落），按对话时间顺序拆分 Q&A，去掉口语填充词。**Q&A 严格按时序，禁止按主题重排。**
3. **中文逐字稿 Markdown**：去填充词，保留关键语气和态度信号
4. **Word 人工纪要**：标题（日期+对象+会议纪要）、Key Takeaway（≤5 个主题组，每条 bullet 一个投资判断，≤60 字）、Q&A（第一人称，逐字稿原话去填充词，零箭头零破折号，追问链用 Re Q / Re A）
5. **AI 纪要对标**：如用户提供了 AI 纪要，逐题对比遗漏、过度确定化、定性信号丢失、张冠李戴

核心铁律：
- **按时序不重排**：Q&A 严格按逐字稿对话顺序，不按主题归类
- **零箭头（→）、零破折号（——）**
- **逐字不概括**：纪要 A = 逐字稿删填充词和口头禅，中间没有"概括"步骤
- **Key Takeaway 是判断不是数据附录**：数据细节放 Q&A

```bash
# 依赖
pip install python-docx

# 生成纪要
# 在 Claude Code 中输入：
# "帮我弄一份人工纪要，逐字稿：[路径]，参考纪要：[路径]，AI 纪要：[路径]（可选）"
```

## 模式 F 输出格式

公司/赛道/术语/估值问题 → HTML 学习报告（带教模式，面向刚入行医药 intern）：

1. **六个核心模块**：一句话定位、赛道归类、业务拆分、药物机制（药企必含）、竞争优势、财务与估值
2. **术语速查**：报告末尾的迷你词典，分医药术语和财务术语两栏
3. **文风**：允许"我们拆开看"式引导，每个 jargon 首次出现跟"小白提示"，不确定信息标注【未确认】
4. **设计**：Inter 字体、浅米底、slate navy accent、琥珀色 callout 框

```bash
# 在 Claude Code 中输入：
# "帮我了解XX公司""这个赛道怎么样""估值怎么看""什么是靶点/Ph2/适应症"
```

## 适用场景

- 卖方分析师访谈（问模型参数、排序、监管判断）
- 公司管理层访谈（问管线进展、商业化、战略）
- KOL/医生访谈（问临床实践、竞品对比）
- 机构股东访谈（问持仓逻辑、仓位配置）
- 分析师全覆盖研究（总结单一分析师多标的、跨年度观点演变）
- 公司深度研报 PPTX（研报文件夹 + 参考模版 → 结构化 slides）
- 英文研报中文转述（领导不读英文，需要结构化摘要 + 事实核实）
