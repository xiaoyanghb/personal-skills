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

### A. 聚合入口页 (show-index.html)

- 框架要求：摒弃过去单一卡片的简陋页面。打造具备**左侧主菜单导航框架**的门户级入口。
- 左侧主菜单组成：至少提供两个主要分区，例如“原型页面展示”区与“需求文档”提取展示区，若系统中构建了“建设词汇表”（名词表、领域模型表）也必须作为菜单单项挂载。
- 核心内容区配置1 - 客户端入口卡片：在原型展示面下呈现诸如 PC端/移动端/后台控制端独立系统入口。
- 核心内容区配置2 - **核心业务流转设计图**：在客户端入口卡片的正下方，如果生成过整体的流转与架构图（Mermaid 流转图等），则必须在醒目位置绘制渲染呈现。
- 聚合入口只负责选择客户端和查看项目资料，不承担客户端内部的页面切换。进入某个客户端后，页面切换完全交给原型自身导航。

### B. 客户端专属查看器 (show-*.html)

对于每个客户端，生成一个独立的**沉浸式联动查看器**。查看器严禁额外生成固定侧边栏、顶部页面菜单或其他与原型自身导航重复的页面切换入口。

#### 1. 信息结构

- 页面采用 `display: flex; height: 100vh;` 布局。
- 查看器只包含以下三个主体：
  1. **原型展示区 (Prototype Pane)**
     - PC/Admin 默认宽度约 72%，Mobile 默认宽度约 50%。
     - 内部使用 iframe 加载 HTML 原型。
     - 原型自身的侧边栏、顶部导航、Tab 和页面入口是整个查看器唯一的页面导航源。
     - Mobile 端 iframe 需包裹在 CSS 绘制的手机外壳中并居中。
  2. **拖拽分割条 (Resizer)**
     - 位于原型区和文档区之间。
     - 宽 5px，背景微灰，鼠标悬停显示 `cursor: col-resize`。
  3. **文档说明区 (Doc Pane)**
     - 占据剩余空间 (`flex: 1`)。
     - 顶部仅显示当前原型页面名称、当前视图名称、收起按钮和返回聚合入口按钮，不提供页面导航。
     - 主体渲染当前页面对应的 Markdown 产品文档。

#### 2. 原型与文档联动

- 原型页面是唯一导航源。用户在原型中切换菜单、路由、Tab、详情页或关键弹窗时，右侧文档必须自动切换到对应页面或章节。
- 页面联动使用标准消息协议：

```js
window.parent.postMessage({
  type: 'prototype-page-change',
  client: 'pc',
  pageId: 'pc-agent-orchestration',
  viewId: 'workflow'
}, '*');
```

- 查看器监听消息并根据 `pageId`、`viewId` 加载文档：

```js
window.addEventListener('message', event => {
  const message = event.data;
  if (!message || message.type !== 'prototype-page-change') return;
  syncPrototypeDocument(message.pageId, message.viewId);
});
```

- `pageId` 必须与 blueprint.md 中的页面 ID 或 HTML 文件名稳定对应。
- `viewId` 用于定位页面内的 Tab、详情、弹窗或文档章节；没有独立章节时回退到该页面文档顶部。
- 每个页面和文档的对应关系必须形成显式映射，不允许通过中文标题模糊匹配：

```js
const pageDocumentMap = {
  'pc-agent-list': { file: 'docs/pc-agent-list.md' },
  'pc-agent-orchestration': {
    file: 'docs/pc-agent-orchestration.md',
    sections: {
      workflow: '工作流编排',
      api: '访问 API',
      logs: '运行日志'
    }
  }
};
```

- 查看器首次载入、iframe 每次 `load`、浏览器前进后退及原型内部路由变化后都要执行同步。
- 同源环境下可读取 iframe 当前 URL 作为回退判断；跨域或 `file://` 环境优先依赖 `postMessage`，不得把父页面直接监听 iframe DOM 点击作为唯一方案。
- 若未匹配到独立文档：
  1. 先回退到当前页面文档；
  2. 仍无文档时显示“该视图暂无独立说明”，原型操作不得被阻断。

#### 3. 文档区交互

- 文档区支持一键收起；收起后原型区自动铺满可用宽度。
- 文档收起时仅在右侧边缘保留一个低干扰的展开把手，不新增顶部工具栏。
- 重新展开后恢复用户上一次调整的文档宽度。
- 拖拽调整宽度时临时设置 iframe `pointer-events: none`，在 `mouseup` 后恢复，确保拖拽流畅。
- 文档切换时保留简短淡入过渡，并将滚动位置重置到对应章节。
- “纯净演示模式”通过收起文档区实现，不额外生成独立导航栏。

#### 4. 原型桥接要求

- 展示系统生成时，为需要联动的原型页面补充轻量桥接逻辑，但不得改变原型业务功能、视觉结构或数据逻辑。
- 多页面 HTML 原型在 `DOMContentLoaded` 时发送当前 `pageId`，并在页面内关键视图切换时发送新的 `viewId`。
- SPA 原型需同时监听 `hashchange`、`popstate`，并包装必要的 `history.pushState` / `history.replaceState` 后触发同步。
- 原型脱离展示器单独打开时桥接逻辑必须静默失效，不显示报错：

```js
if (window.parent !== window) {
  window.parent.postMessage({
    type: 'prototype-page-change',
    client: 'pc',
    pageId: document.body.dataset.pageId,
    viewId: location.hash.replace('#', '') || 'default'
  }, '*');
}
```

### C. 多端切换原则

- PC、移动端、管理后台之间的切换只发生在 show-index.html。
- 客户端专属查看器内部不再重复提供“PC端 / 移动端 / 管理后台”切换菜单。
- 从查看器返回其他客户端时，使用文档区顶部的“返回项目入口”按钮或浏览器返回操作。

## 代码实现要求 (Implementation)

- 单文件交付：每个 show-*.html 的 CSS、JS、Markdown 渲染和拖拽逻辑全部内嵌。
- Markdown 渲染：引入 Marked.js，并对加载失败、空文档和未匹配章节提供友好回退。
- 联动配置：页面与文档映射集中定义，禁止将映射散落在多个点击事件中。
- 状态持久化：使用 localStorage 保存文档区展开状态和分栏宽度；存储失败不得影响核心操作。
- 安全性：处理 `postMessage` 时校验消息结构；部署到明确域名后应进一步校验 `event.origin`。
- 可访问性：分割条支持键盘左右方向键调整宽度，收起/展开按钮提供明确的 `aria-label`。
- 用户体验：原型页面切换不应刷新整个展示器；文档加载和拖拽过程必须流畅无卡顿。

## 验收标准 (Acceptance Criteria)

- 查看器中不存在与原型自身重复的左侧菜单或顶部页面菜单。
- 点击原型自身任意一级页面入口后，右侧文档在 300ms 内切换到正确内容。
- 原型内切换关键 Tab 或功能视图时，右侧能够定位到对应文档章节。
- 收起文档区后原型铺满可用空间，展开后恢复上次宽度。
- 原型单独打开时功能完整，不依赖展示器运行。
- 文档缺失、映射缺失或消息异常时，原型仍可正常操作。

## 结束提示

- 生成所有文件后，提示我：“沉浸式联动展示系统已生成。页面切换由原型自身导航驱动，右侧文档将自动同步；请打开 show-index.html 开始演示。至此，原型开发流程结束。”
