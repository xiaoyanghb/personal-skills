# 步骤五：生成交互式原型展示系统 (Interactive Showcase Generation)

## 启动条件 (Trigger)

- 此步骤不自动执行。
- 只有当我发出明确指令（如“生成原型展示页”或“项目收尾，生成演示”）时，你才执行此步骤。

## 核心任务 (Core Task)

- 基于 blueprint.md 中定义的客户端范围，生成一套包含入口页和各端专属查看器的展示系统。
- 文件产出清单:
  1. show-index.html (聚合入口，仅当多端时生成)
  2. show-mobile.html (移动端查看器)
  3. show-pc.html / show-admin.html (PC/后台查看器)

## 详细生成规范 (Detailed Specifications)

### A. 聚合入口页 (index.html)

- 框架要求：摒弃过去单一卡片的简陋页面。打造具备**左侧主菜单导航框架**的门户级入口。
- 左侧主菜单组成：至少提供两个主要分区，例如“原型页面展示”区与“需求文档”提取展示区，若系统中构建了“建设词汇表”（名词表、领域模型表）也必须作为菜单单项挂载。
- 核心内容区配置1 - 客户端入口卡片：在原型展示面下呈现诸如 PC端/移动端/后台控制端 独立系统入口。此外，必须增加一个**“演示模式（纯净界面）”开关控制触发器**供客户展示使用。
- 核心内容区配置2 - **核心业务流转设计图**：在客户端入口卡片的正下方，如果生成过整体的流转与架构图（Mermaid 流转图等），则必须在醒目位置绘制渲染呈现。

### B. 客户端专属查看器 (show-*.html)

对于每个客户端，生成一个独立的展示文件。必须实现可拖拽调节宽度的分栏布局。

- 布局结构 (Flex Layout):
  - 页面采用 display: flex; height: 100vh; 布局。
  - 1. 侧边栏 (Sidebar)：固定宽度（如 250px），列出页面导航。
  - 2. 原型展示区 (Prototype Pane)：
    - PC/Admin默认宽度：75% (3/4)。
    - Mobile默认宽度：50% (或足够容纳手机壳的宽度)。
    - 内部嵌入 iframe 加载 HTML 原型。
    - Mobile特有：iframe 需包裹在 CSS 绘制的 iPhone 外壳中并居中。
  - 3. 拖拽分割条 (Resizer)：
    - 位于展示区和文档区之间。
    - 宽 5px，背景微灰，鼠标悬停显示 cursor: col-resize。
  - 4. 文档说明区 (Doc Pane)：
    - 占据剩余空间 (flex: 1)。
    - 用于渲染 Markdown 文档。
- 核心交互逻辑 (JS Logic):
  - Markdown渲染：引入 Marked.js，点击侧边栏链接时，fetch 对应的 .md 文件并渲染到文档区。
  - 拖拽功能 (Drag & Resize):
    - 监听分割条的 mousedown 事件。
    - 在 mousemove 中动态计算并更新“原型展示区”的宽度（百分比或像素）。
    - 在 mouseup 中停止拖拽。
    - 确保 iframe 在拖拽过程中不会捕获鼠标事件（可在拖拽时临时给 iframe 加上 pointer-events: none）。

## 代码实现要求 (Implementation)

- 单文件交付：所有 CSS（含手机壳样式、Resizer样式）和 JS（含拖拽逻辑、Markdown解析）必须内嵌在同一个 HTML 文件中。
- 用户体验：拖拽时应当流畅无卡顿。

## 结束提示

- 生成所有文件后，提示我：“展示系统已生成（支持拖拽调节视图比例）。请打开 show-index.html 开始演示。至此，原型开发流程结束。”
