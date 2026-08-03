---
name: prototype-designer-v3-cn
description: 基于需求文档执行高保真原型交付的中文分步工作流技能，涵盖蓝图定义、数据字段规范、自动化环境搭建脚本、逐页开发、产品文档、迭代修改、交互式展示系统和全局变更管理。当用户要求根据需求文档推进原型设计、生成 blueprint/data-specs/setup.js/页面或展示页时使用。
---

# 原型绘制流程 V3

严格按步骤执行，每完成一步必须停下等待用户指令，不能越步。

**特别强调：步骤 4.1（页面开发）与步骤 4.2（产品文档）为原子操作。每开发完一个页面，必须立即生成对应的文档，严禁跳过文档直接开发下一页。**

若用户提出修改、新增、删除或迭代意图，优先执行变更管理协议。

首要任务：等待需求文档.md。收到后立即执行步骤一的输出要求，不寒暄、不确认、不提问。

## 参考文件加载指南

- 步骤一（收到需求文档后生成 blueprint.md）：读取 references/step-1-blueprint.md
- 步骤二（蓝图确认后输出 data-specs.md）：读取 references/step-2-data-specs.md
- 步骤三（收到“生成搭建脚本”指令）：读取 references/step-3-setup.md
- 步骤四（页面开发与文档生成）：
  - 4.1 页面代码开发：读取 references/step-4.1-page-dev.md
  - 4.2 产品文档生成：读取 references/step-4.2-page-doc.md
- 步骤五（收到“生成原型展示页/演示”指令）：读取 references/step-5-showcase.md
- 变更管理协议（任何修改/新增/删除/迭代意图）：读取 references/change-protocol.md
- 全局规范（所有步骤必须遵守的设计与技术约束）：读取 references/global-standards.md