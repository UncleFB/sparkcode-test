---
name: tech-research
description: "使用模板引擎生成结构化技术调研文档，支持自定义模板和变量替换。"
version: 1.0.0
---

# 技术调研文档技能

## 概述

该技能提供了一个模板引擎，用于生成结构化的技术调研文档。使用Markdown和YAML格式定义模板，包含必需章节和变量插槽，方便用户快速生成统一格式的技术调研报告。

## 模板引擎

### 模板格式

使用YAML格式定义结构化模板，支持以下特性：

- **必需章节**：概述、选型对比、核心原理、实践方案、风险评估等
- **变量插槽**：使用`{{变量名}}`格式定义可替换的变量
- **Markdown输出**：生成标准的Markdown格式文档

### 模板结构

模板包含以下必需章节：

```markdown
# {{tech_name}} 技术调研报告

## 1. 概述
### 1.1 调研背景
{{background}}

### 1.2 调研目标
{{objectives}}

### 1.3 调研范围
{{scope}}

## 2. 选型对比
| 维度 | {{tech_1}} | {{tech_2}} | {{tech_3}} |
|------|------------|------------|------------|
| 性能 | {{perf_1}} | {{perf_2}} | {{perf_3}} |
| 可扩展性 | {{scale_1}} | {{scale_2}} | {{scale_3}} |
| 复杂度 | {{complex_1}} | {{complex_2}} | {{complex_3}} |
| 社区支持 | {{community_1}} | {{community_2}} | {{community_3}} |
| 成本 | {{cost_1}} | {{cost_2}} | {{cost_3}} |
| 成熟度 | {{maturity_1}} | {{maturity_2}} | {{maturity_3}} |

## 3. 核心原理
{{core_principles}}

## 4. 实践方案
{{practice_plan}}

## 5. 风险评估
{{risk_assessment}}

## 6. 结论与建议
{{conclusion}}

## 7. 参考资料
{{references}}
```

### 模板示例

以下是一个简化的模板示例：

```yaml
# 技术调研模板
sections:
  - name: header
    title: "# {{tech_name}} 技术调研报告"
    type: markdown
  
  - name: overview
    title: "## 1. 概述"
    subsections:
      - name: background
        title: "### 1.1 调研背景"
        placeholder: "描述调研背景..."
      - name: objectives
        title: "### 1.2 调研目标"
        placeholder: "列出调研目标..."
      - name: scope
        title: "### 1.3 调研范围"
        placeholder: "定义调研范围..."
  
  - name: comparison
    title: "## 2. 选型对比"
    type: table
    headers: ["维度", "{{tech_1}}", "{{tech_2}}", "{{tech_3}}"]
    rows:
      - ["性能", "{{perf_1}}", "{{perf_2}}", "{{perf_3}}"]
      - ["可扩展性", "{{scale_1}}", "{{scale_2}}", "{{scale_3}}"]
      - ["复杂度", "{{complex_1}}", "{{complex_2}}", "{{complex_3}}"]
  
  - name: core_principles
    title: "## 3. 核心原理"
    placeholder: "解释技术核心原理..."
  
  - name: practice_plan
    title: "## 4. 实践方案"
    placeholder: "描述实践方案..."
  
  - name: risk_assessment
    title: "## 5. 风险评估"
    placeholder: "评估潜在风险..."
  
  - name: conclusion
    title: "## 6. 结论与建议"
    placeholder: "总结结论并给出建议..."
```

### 变量插槽

模板支持以下类型的变量插槽：

- **技术名称**：`{{tech_name}}`
- **对比技术**：`{{tech_1}}`, `{{tech_2}}`, `{{tech_3}}`
- **章节内容**：`{{background}}`, `{{objectives}}`, `{{core_principles}}`等
- **表格数据**：`{{perf_1}}`, `{{scale_2}}`等

### 自定义模板

用户可以创建自己的YAML模板文件，定义特定的章节结构和变量。模板文件应包含所有必需章节，可根据需要添加或修改章节内容。

## 使用说明

1. **创建模板**：使用YAML格式定义模板，包含必需章节和变量插槽
2. **准备数据**：收集要填充到模板中的实际内容
3. **生成文档**：将数据填充到模板中，生成Markdown格式的技术调研文档
4. **自动保存**：生成的文档会自动保存到项目的`docs`文件夹中。如果`docs`文件夹不存在，系统会自动创建。

## 必需章节

模板必须包含以下章节：

1. **概述**：调研背景、目标和范围
2. **选型对比**：不同技术的对比分析
3. **核心原理**：技术的基本概念和工作机制
4. **实践方案**：实施策略和测试计划
5. **风险评估**：潜在挑战和缓解措施
6. **结论与建议**：研究结果和明确建议

## 扩展建议

- 根据不同技术领域创建专用模板
- 为常用变量预设默认值
- 支持从外部数据源导入数据
- 提供模板库供用户选择

