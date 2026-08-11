[English](README.md) · [**简体中文**](README.zh-CN.md) · [한국어](README.ko.md) · [Русский](README.ru.md)

# 中国旅行指南

一项面向 Codex 的 Agent Skill，帮助国际旅客在中国大陆获得可执行、以官方一手来源优先的协助，同时拒绝对动态或关乎安全的事实作出虚假确定性承诺。

> **状态与时效性：** 本仓库包含持续维护的指南和政策快照，并非保证。移民入境、支付、交通、营业时间、医疗信息、紧急联系方式和预订规则均可能变化；采取行动前，请通过最新官方来源核实与行程密切相关的关键细节。

## 为什么使用此 Skill

旅行问题的回答往往既要立即有用，又要诚实说明仍需核实的事项。此 Skill 会将旅客的具体情况转化为可行的下一步，指出可能改变结果的条件，并引导至相应官方机构，而不是将过时信息当作确定事实呈现。

## 覆盖范围

| 领域 | 此 Skill 的作用 | 内置防护措施 |
| --- | --- | --- |
| 签证与入境 | 根据护照、目的、日期、路线、口岸和后续行程评估可能的入境途径。 | 如缺少必要事实，使用 **资格尚无法确定**；最终是否准予入境由移民管理部门决定。 |
| 支付 | 协助设置和排查移动支付、国际银行卡、现金及银行卡替代方案。 | 引用可能变化的限额、费用或支持的卡种前，先查阅最新官方来源。 |
| 铁路与本地交通 | 说明 12306 出行、车站细节和本地交通规划。 | 将时刻表、票价、订票规则和车站流程视为实时信息。 |
| 翻译 | 翻译可见的旅行文本，并协助制作实用沟通卡片。 | 对含义不明确的文本作出标记而非猜测；未经确认，不承诺过敏安全。 |
| 药品包装翻译 | 翻译清晰可辨的标签、成分、用法、警告和批准信息。 | 不提供个体化用药剂量、相互作用评估或安全性确认。 |
| 紧急情况 | 优先提供即时安全行动和稳定的全国紧急指南。 | 不保证有英语接线员；建议采用安全的口译备用方案。 |
| 外国旅客领事协助 | 在护照遗失等事件后，引导旅客联系其本国大使馆或领事馆。 | 要求从旅客本国政府当前的官方页面核验使领馆联系方式。 |
| 行程 | 提供现实可行的路线建议，并包含时间安排、预订核查和替代方案。 | 核验运营方的实时要求，并为闭馆、延误或售罄提供备用方案。 |

## 快速开始

最简单的安装方式是使用开放的 Agent Skills 安装器：

```bash
npx skills add plaxkk/china-travel-guide --skill china-travel-guide -g -a codex -y
```

使用 `npx skills` 时，省略 `-g` 可安装到当前项目的代理专用 Skill 目录，而非全局 Codex skills 目录。

如需不依赖其他工具，手动安装到 Codex：

```bash
git clone https://github.com/plaxkk/china-travel-guide.git
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R china-travel-guide/skills/china-travel-guide "${CODEX_HOME:-$HOME/.codex}/skills"
```

更新由安装器管理的副本：

```bash
npx skills update -g china-travel-guide
```

对于手动安装，请再次拉取仓库并再次复制 Skill 目录。

## 试试看

在 Codex 中使用以下提示：

```text
使用 $china-travel-guide 核查我的护照、路线、日期和目的是否可能符合免签入境中国大陆的条件。
使用 $china-travel-guide 排查我的国际银行卡为何无法在 Alipay（支付宝）使用，并给我实用的备用方案。
使用 $china-travel-guide 规划北京五日游，并从官方一手来源核验实时预订要求。
使用 $china-travel-guide 协助我处理护照在上海被盗的情况。先给出紧急行动。
```

## 工作方式

此 Skill 从 [`SKILL.md`](skills/china-travel-guide/SKILL.md) 开始，并按需逐步加载与问题相关的资源：[`data/`](skills/china-travel-guide/data/) 中维护的政策和旅行数据、[`references/`](skills/china-travel-guide/references/) 中的官方来源注册表、[`scripts/`](skills/china-travel-guide/scripts/) 中的验证辅助工具，以及 [`tests/`](skills/china-travel-guide/tests/) 中的行为和单元测试。

本仓库通过 [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json) 打包为仅包含 Skill 的 Codex 插件；manifest 将 `./skills/` 声明为 Skill 集合目录。

对于动态的实务问题，它先从[官方来源注册表](skills/china-travel-guide/references/official-sources.md)开始，再核查相应主管机构的当前页面。回复会区分已确认的事实、有条件的结论和缺失的信息。

## 安全与信任模型

- 当最新官方核实结果与随附快照冲突时，以最新官方核实结果为准，并报告差异。
- 在必要事实和当前来源足以支持前，将入境、安全、资金和当日出行建议保持为有条件的表述。
- 对生命或安全的即时威胁，先给出紧急行动；不要因研究或行程细节而延误。
- 仅在药品包装文字可见且清晰可辨时翻译。个体化剂量、药物相互作用和适用性必须由持证药师或临床医生处理。
- 对于领事支持，使用旅客本国政府的官方使领馆页面。不要将中国的 12308 服务视为对外国旅客的领事保护。

## 仓库结构

```text
.codex-plugin/
└── plugin.json                     # Codex 插件清单
skills/
└── china-travel-guide/
    ├── SKILL.md                    # 运行时指令与资源路由
    ├── agents/openai.yaml          # 面向 Codex 的 Skill 元数据
    ├── data/                       # 维护中的政策、应急、短语和路线快照
    ├── references/                 # 官方来源注册表
    ├── scripts/                    # Skill 验证器
    └── tests/                      # 行为用例清单与 Skill 单元测试
tests/
└── test_plugin_layout.py           # 仓库打包集成测试
```

## 验证

请在仓库根目录运行以下检查。前两条命令使用本地 Codex 系统 Skill 路径，该路径可能因环境而异。

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/plugin-creator/scripts/validate_plugin.py" .
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skills/china-travel-guide
python3 skills/china-travel-guide/scripts/validate_skill.py
python3 skills/china-travel-guide/scripts/validate_visa_policies.py
python3 -m unittest discover -s skills/china-travel-guide/tests -v
python3 -m unittest discover -s tests -v
```

根据已提交的构件，仓库当前包含 18 个行为用例，以及覆盖 Skill 与仓库打包检查的 9 个单元测试。这些是清单数量，并非覆盖率声明。

## 数据时效性

政策维护者应以[官方来源注册表](skills/china-travel-guide/references/official-sources.md)作为更新起点。对于每一项与行程密切相关的变更，请更新来源 URL、来源日期和核验日期，然后确认当前官方页面仍支持该指南。

## 贡献

贡献应保留“维护的快照”和“实时官方核实”之间的区别。修改与行程密切相关的指南时，请包含来源 URL、来源日期和核验日期；更新相关数据或参考文件；并在提交变更前运行[验证](#验证)部分中的所有验证器。`README.md` 是规范版本：任何 README 变更都必须在同一份拉取请求中同步更新全部四个语言版本。

## 免责声明

本仓库独立运营，与政府机构、OpenAI、交通运营商、大使馆、医疗服务提供者均无关联。它不能替代移民主管部门、法律顾问、临床医生、药师、紧急救援人员或领事官员。

## 许可

目前未包含开源许可证。除非仓库所有者添加许可证，否则保留所有权利。
