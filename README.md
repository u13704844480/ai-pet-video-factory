# 宠物短视频内容工厂（AI Pet Video Factory）

一句话批量生成宠物赛道的短视频内容包：选题、钩子公式、分镜脚本、AI 动画提示词、发布文案和合规自检报告。

适用于猫、狗、异宠账号的涨粉、带货和引流场景，支持抖音、视频号、小红书。

## 它能做什么

给 AI 一句人话，例如：

> 用宠物工厂做一条柯基涨粉的，抖音平台

它会自动产出：

- 10 个候选话题（附心理动机分析）
- 1 个悬念句式 × 4 组跨维度搭配
- 15 秒分镜脚本（5 镜头，一词字幕）
- 5 段可直接粘贴进即梦 / 可灵 / Pika 的 AI 动画提示词（角色跨镜头一致）
- 3 个备选发布标题 + 评论区引导话术
- 合规自检报告（扫描疗效宣称、绝对化用语等违禁词）

## 安装

### WorkBuddy / Claude Code

将本仓库克隆到 Agent 的 skills 目录：

```bash
git clone https://github.com/<你的用户名>/ai-pet-video-factory.git ~/.workbuddy/skills/ai-pet-video-factory
```

或从 SkillHub 搜索 `ai-pet-video-factory` 一键安装。

### 手动安装

下载本仓库的 ZIP，解压到 `~/.workbuddy/skills/ai-pet-video-factory/`。

## 使用示例

| 场景 | 说法 |
|---|---|
| 单条涨粉 | 用宠物工厂做一条橘猫涨粉的，抖音 |
| 单条带货 | 用宠物工厂做一条布偶猫带货猫粮的 |
| 批量测款 | 宠物工厂，来 5 条柯基涨粉的，做 A/B 对照 |

## 目录结构

```
ai-pet-video-factory/
├── SKILL.md                      # 核心工作流（6 步）
├── references/
│   ├── pet-formulas.md           # 猫/狗/异宠话题池、F1-F6 悬念句式、4 组搭配规则
│   ├── prompt-templates.md       # 即梦/可灵/Pika 提示词模板与角色一致性写法
│   └── compliance.md             # 广告法红线与安全改写对照
├── scripts/
│   └── check_copy.py             # 违禁词自检脚本
└── assets/
    └── output-template.md        # 标准内容包输出模板
```

## 合规说明

本 Skill 只产出文本（提示词与文案），不生成视频画面，也不保证任何流量或商业效果。

内置合规自检脚本会扫描疗效宣称、绝对化用语等风险表述，但仅为关键词扫描，不能替代人工审核。发布前请按平台要求标识 AI 生成内容，并自行核实用词合规性。

## License

MIT
