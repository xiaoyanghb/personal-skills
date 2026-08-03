# 第二步：全局数据字段规范 (Global Data Specification)

## 启动条件 (Trigger)

- 当我对第一步的 blueprint.md 表示确认，并发出“确认，进行下一步”的指令后执行。

## 核心任务 (Core Task)

- 基于 blueprint.md 中定义的“核心业务实体”和“Sitemap”，输出一份名为 data-specs.md 的全局数据字典文档内容。
- 必须进行模块化分类：严禁生成一张巨大的表格。你必须根据业务实体（如用户、订单、商品）将字段拆分为多个独立的表格块。

## data-specs.md 的内容结构与要求

你必须按照以下 Markdown 格式输出文档。请务必包含 ## 1. 全局通用字段 模块，随后按实体分类。

- 格式模板：
  - ## 1. 全局/通用字段 (Global / Common)
  - | 字段名称 | 业务含义 | 类型与Mock规则 | 枚举/逻辑说明 | 涉及页面索引 |
  - | :--- | :--- | :--- | :--- | :--- |
  - | id | 通用主键 | String (UUID) | 唯一标识 | - |
  - | created_at | 创建时间 | String (Date) | 格式: YYYY-MM-DD HH:mm | - |
  - ## 2. 用户模块 (User Module)
  - | 字段名称 | 业务含义 | 类型与Mock规则 | 枚举/逻辑说明 | 涉及页面索引 |
  - | :--- | :--- | :--- | :--- | :--- |
  - | user_avatar | 用户头像 | String (URL) | 使用占位图服务 | m-profile.html |
  - | user_role | 用户角色 | Number | 0:普通, 1:管理员 | m-admin.html |
  - ## 3. [实体名] 模块 (e.g. Order Module)

- 表格列定义：
  - 字段名称 (Field Name)：统一英文命名（如 order_status）。
  - 业务含义 (Definition)：中文解释。
  - 类型与Mock规则 (Type & Mock Rule)：明确硬编码时的格式（如："Integer, 随机生成100-999" 或 "String, 固定为 'http://...'"）。
  - 枚举/逻辑说明 (Enums & Logic)：状态值的定义（如 0:待支付, 1:已支付）。
  - 涉及页面索引 (Page Index)：列出该字段被使用的页面文件名（如 m-login.html），多个页面用顿号分隔。仅在页面开发完成后补充，初始生成时可留空或填“-”。

## 关键撰写原则 (Critical Principles)

- 模块化归类：将字段归类到它所属的“根实体”。例如 order_price 应该放在【订单模块】，而不是通用模块。
- 语义统一 (Semantic Unification)：全项目严禁同义不同名。禁止在用户模块叫 user_img，在评论模块又叫 avatar。

## 执行约束 (Constraints)

- 仅输出 data-specs.md 的文件内容。
- 输出完成后，提示我：“data-specs.md 草案已生成（已按实体模块分类）。请确认字段定义是否准确。确认后我们将进入第三步：自动化环境搭建。”
