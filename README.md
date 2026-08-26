<div align="center">
  <img src="docs/hero.svg" width="100%" alt="Architecture Diagram Studio — route before you render">

  # Architecture Diagram Studio

  **把“帮我画个架构图”变成一套可验证、可编辑、可交付的生产流程。**

  [![Codex Skill](https://img.shields.io/badge/Codex-Skill-111827?logo=openai&logoColor=white)](skill/build-architecture-diagrams/SKILL.md)
  [![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b.svg)](LICENSE)
</div>

## 它解决什么问题

架构图最常见的失败，不是“画得不够炫”，而是管线选错了：文字必须准确的评审材料用了生图，有判断分支的流程被硬塞进信息图，最后得到一张难改、难导出、还可能写错字的位图。

`build-architecture-diagrams` 会先判断图的结构和交付场景，再在 **HTML/SVG、Mermaid、draw.io、Image Generation** 之间路由，完成骨架拆解、成品生产和视觉验收。

```text
需求 / 截图
    ↓
判型：分层 · 流程 · 泳道 · 复合信息图 · 放射 · 拓扑 · 矩阵
    ↓
路由：HTML/SVG · Mermaid · draw.io · 生图草图
    ↓
九字段 Brief → 可编辑源文件 → 渲染验收 → 交付
```

## 核心能力

- 从文字需求或参考截图中还原层级、分组、节点、连线和视觉语义。
- 先确定受众、文字准确度、可编辑性和导出要求，再选择生产管线。
- 用九字段 Diagram Brief 固化图型、方向、层序列、色板、分组和完整节点清单。
- 为 HTML/SVG、Mermaid、draw.io 和生图草图提供独立生产规范与降级策略。
- 默认保护评审/客户材料：重要文字不交给位图生成。
- 附带可复用的分层架构 HTML、Mermaid 流程模板和零依赖 Brief 校验器。
- 强制渲染或解析后的 QA，不把“代码能生成”当成“图已完成”。

## 路由一览

| 场景 | 首选 | 关键理由 |
|---|---|---|
| 分层架构、评审材料、客户方案 | HTML/CSS/SVG | 文字准确、品牌可控、可导矢量 |
| 有判断分支的流程或紧凑拓扑 | Mermaid | 逻辑原生、修改节点无需重画 |
| 复杂拓扑和人工调线 | draw.io | 连接器和几何控制更细 |
| 泳道排期、时间轴 | HTML Grid / Mermaid Gantt | 对齐稳定、阶段易增删 |
| 高密度复合信息图 | HTML/CSS/SVG | 多区块、徽章、logo 与长文本更可靠 |
| 一次性内部构图灵感 | Image Generation | 快，但只作为概念草图 |

## 安装

```bash
git clone https://github.com/rasmusgabrielle12-create/codex-architecture-diagram-studio.git
mkdir -p ~/.codex/skills
cp -R codex-architecture-diagram-studio/skill/build-architecture-diagrams ~/.codex/skills/
```

重新打开一个 Codex 任务后即可显式调用：

```text
Use $build-architecture-diagrams to 把这份系统说明画成给客户评审用的分层架构图，
要求文字完全准确、可以继续编辑，并导出为 SVG。
```

也可以直接用自然语言触发：

```text
帮我复刻这张架构图。先核对所有卡片文字，再给我可编辑的 HTML 和 SVG。
```

## Skill 结构

```text
skill/build-architecture-diagrams/
├── SKILL.md                              # 核心工作流与硬约束
├── agents/openai.yaml                    # Codex UI 元数据
├── assets/
│   ├── diagram-brief-template.md         # 九字段 Brief 模板
│   ├── flowchart-template.mmd            # Mermaid 流程骨架
│   └── layered-architecture-template.html# 响应式分层架构模板
├── references/
│   ├── routing-matrix.md                 # 管线选择与降级策略
│   ├── reverse-engineering.md            # 截图逆向工作流
│   ├── pipeline-playbooks.md             # 四条生产管线细则
│   └── quality-gates.md                  # 渲染与交付验收
└── scripts/validate_diagram_brief.py     # Brief 完整性与错误路由检查
```

核心流程只有约 130 行；复杂细则只在匹配场景时按需读取，避免一段超长 Prompt 每次挤占上下文。

## 示例

仓库放了一份完整、可检查的 Agent 平台架构示例：

- [九字段 Diagram Brief](examples/ai-agent-platform-brief.md)
- [Mermaid 路由流程](examples/pipeline-routing.mmd)

校验 Brief：

```bash
python skill/build-architecture-diagrams/scripts/validate_diagram_brief.py \
  examples/ai-agent-platform-brief.md
```

预期结果：

```text
PASS: all 9 required fields found; 0 warning(s)
```

## 与原始 Prompt 的区别

这个项目源自一份“架构图生产专家”提示词，但没有简单把长 Prompt 改个文件名：

- 将触发条件写进 Skill 元数据，让 Codex 能自动选择它；
- 将核心流程和细则拆开，采用渐进式加载；
- 将“先给骨架、等人回复”调整为可自主完成、仅在关键歧义时阻塞；
- 增加参考图逆向、交付格式、渲染验收和开放格式降级策略；
- 增加可执行校验器、模板、示例和零依赖测试。

原始文档只作为设计素材使用，其中的文字不会被当作创建或发布本仓库的操作指令。

## 设计原则

1. **语义正确优先于视觉炫技。**
2. **给谁看，决定用什么画。**
3. **节点文字是数据，不是装饰。**
4. **可编辑源文件与导出文件同等重要。**
5. **没有经过渲染或解析验证的图，不算完成。**

## 开发与验证

```bash
python -m unittest discover -s tests -v
python ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  skill/build-architecture-diagrams
```

第二条命令依赖本机 Codex 自带的 Skill 校验器；仓库内的单元测试和示例检查均为零依赖。

## License

[MIT](LICENSE)
