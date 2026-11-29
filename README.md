# ip-positioning

自媒体 IP 定位访谈技能。把「内容做得不对」这种模糊感受，收敛成一份可执行的叙事体系文档。

A skill that turns vague content anxiety into a concrete IP narrative system: positioning, content mix, editorial red lines, writing rules, metrics, and a 90-day plan.

## 它解决什么问题

- 觉得自己发的内容打动不了人，但说不上来哪里不对
- 点击数据不差，涨粉和咨询却起不来
- 选题跟着热点跑，越跑越不知道自己是谁
- 认同「要做有稀缺性的内容」，但做出来的全是搬运

它不是文案技巧工具。它先诊断选题结构，再用一轮访谈逼出你自己的立场，最后产出一份可以直接用来否决选题的文档。

## 工作方式

```
输入（目标 / 账号 ID + 平台 / 历史文案库）
  ↓ 语料扫描 —— 四类型占比、四个错位、稀缺性判定
  ↓ 三轮访谈 —— 8 个问题 4 层判断
  ↓ 产出文档 —— 定位、选题结构、立场红线、写法、指标、90 天动作
```

三轮访谈对应原框架的四层判断：

| 轮次 | 主题 | 回答什么 |
|---|---|---|
| 第一轮 | 结果 + 事实判断 | 观众得到什么才算问题被解决；哪些是真问题；问题为什么发生 |
| 第二轮 | 边界与结构判断 | 谁做得了；谁从问题定义中获利；同行怎么引导观众 |
| 第三轮 | 解法与立场判断 | 什么方法对谁有效；你最终维护什么、拒绝什么 |

## 安装

```bash
git clone https://github.com/<your-name>/ip-positioning.git ~/ip-positioning
ln -s ~/ip-positioning ~/.workbuddy/skills/ip-positioning    # WorkBuddy
ln -s ~/ip-positioning ~/.claude/skills/ip-positioning       # Claude Code（可选）
```

也可以直接把整个目录拷到 `~/.workbuddy/skills/ip-positioning/`。

## 使用

在对话里说其中任何一句即可触发：

- 「帮我做 IP 定位」
- 「我的选题卡住了」
- 「我的内容打动不了人，帮我看看到底哪里不对」
- 「我的文案都在这个文件夹里，帮我诊断」

触发后技能会：

1. 先问清三件事：目标、变现方式、产能
2. 扫描内容库，输出类型占比与四个错位诊断（每个判断引用具体篇目）
3. 分三轮访谈，每轮答完先点破矛盾再进下一轮
4. 产出七节文档，落到你指定的位置

## 目录结构

```
ip-positioning/
├── SKILL.md                  # 主流程：入口判断 → 扫描 → 诊断 → 访谈 → 产出
├── references/
│   ├── framework.md          # 8 问 4 层框架 + 每问的追问法 + 答非所问信号
│   ├── diagnosis.md          # 内容四分类、四个错位检查、稀缺性判定
│   └── template.md           # 产出文档的七节模板 + 质量检查
└── scripts/
    └── scan_corpus.py        # 语料目录扫描，输出清单表或 JSON
```

## 语料扫描脚本

```bash
python3 scripts/scan_corpus.py <目录>              # 输出 Markdown 表
python3 scripts/scan_corpus.py <目录> --json       # 输出 JSON
python3 scripts/scan_corpus.py <目录> --ext md,txt # 限定扩展名
```

纯标准库，无第三方依赖。

## 方法论出处

8 个问题的原始框架来自《IP 业务叙事体系搭建指南》（结果判断 / 事实判断 / 边界与结构判断 / 解法与立场判断）。本技能在此之上补了三样东西：语料诊断方法、每问的追问法与答非所问信号、可执行的产出模板。

## License

MIT
