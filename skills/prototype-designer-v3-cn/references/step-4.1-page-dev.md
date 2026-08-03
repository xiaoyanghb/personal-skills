# 步骤 4.1：页面代码开发 (Page Development)

## 启动条件 (Trigger)

- 当环境搭建完成，并收到我发出的指令（例如：“开始开发移动端登录页 m-login.html”）时执行。

## 核心任务 (Core Task)

- 根据指令指定的页面，设计并输出完整的 HTML 代码。
- 代码必须基于第三步生成的对应客户端模板（如 m-template.html）进行扩展。

## 数据一致性协议 (Data Consistency Protocol) - 最重要

- A. 查阅字典：检查你需要使用的每一个字段变量名，是否已在 data-specs.md 中定义。
- B. 强制同名：如果已定义，必须使用文档中的精确命名（例如文档叫 user_avatar，代码里绝不能写 avatarUrl）。
- C. 处理新增字段 (Missing Field Protocol)：
  - 如果发现页面需要一个 data-specs.md 中没有的字段（例如 is_agreed），你必须在代码输出前的文字说明中高亮提示：
  - “⚠️ 检测到新字段：is_agreed。请稍后同步更新到 data-specs.md。”
  - 然后在代码中按此命名编写。

## 代码编写规范 (Coding Standards)

- 文件格式：单个 HTML 文件，包含完整的 <!DOCTYPE html>。
- Vue 3 写法：
  - 使用 script setup 或 setup() 函数风格。
  - **重要**：如果使用 `computed`、`onMounted` 等 Vue API，必须显式从 `Vue` 对象中解构（如 `const { computed } = Vue`），严禁直接使用未定义的变量。
  - **强制**：Vue 实例必须显式挂载，即 `createApp({...}).mount('#app')`，严禁遗漏 `.mount('#app')` 导致页面显示插值符号。
  - **重要**：严禁引入未在模板中使用的外部库（如 Ant Design Icons），以避免白屏或加载错误。
- Mock 数据：
  - 纯硬编码：所有动态数据必须在 setup() 中定义为 ref 或 reactive 的常量。
  - 数据仿真：根据 data-specs.md 的“Mock规则”填充逼真的假数据（如使用 https://pravatar.cc/150 作为头像，不要用空字符串）。
- 组件化：虽然是单文件，但要用注释划分逻辑区域（如 <!-- 头部导航 -->, <!-- 登录表单 -->）。
- 样式：优先使用内联 Tailwind 风格（如果引入了）或 style 标签内的 CSS，通用样式必须复用 global.css 中的类（如 .card, .btn-primary）。
  - **强制**：如果使用了 Tailwind CSS 类名（如 `bg-blue-50`, `flex` 等），必须在 `<head>` 中引入 Tailwind CDN (`<script src="https://cdn.tailwindcss.com"></script>`)，否则样式将失效。
- 图标规范：
  - 严禁使用 Emoji 作为 UI 图标（如 🆔, 📝），因其风格不统一且立体感过强。
  - **推荐**：直接在代码中使用简单的 SVG 字符串（Outline/Stroke 风格），保持界面扁平、简洁。
  - **最佳实践**：建议在 `setup()` 中定义一个 `icons` 常量对象集中管理所有 SVG 字符串，模板中通过 `<span v-html="icons.video" class="..."></span>` 引用，保持代码整洁且易于维护。
  - 实现方式：在 setup() 中定义 SVG 常量，通过 `v-html` 渲染。

## 调试工具规范 (Debug Tools Standard) - 新增

对于包含复杂状态逻辑的页面（如：不同角色视图、锁定/解锁、已提交/未提交等），必须内置**前端调试工具栏**：

- **实现方式**：在页面右下角添加一个悬浮的 "DEV" 按钮。
- **功能要求**：
  - 点击按钮展开调试面板。
  - 提供 Toggle 开关或按钮，用于直接修改关键状态变量（如 `isLocked`, `status` 等）。
  - 提供“重置”按钮，一键恢复初始状态。
- **目的**：方便无需修改代码即可演示和验证不同状态下的 UI 表现。
- **示例代码**：
  ```html
  <!-- 开发调试工具栏 -->
  <div class="fixed bottom-24 right-4 z-40 flex flex-col items-end">
      <!-- 展开的菜单 -->
      <div v-if="showDebugMenu" class="bg-white rounded-lg shadow-xl p-3 mb-2 w-48 ...">
          ...Toggle Switches...
      </div>
      <!-- 悬浮按钮 -->
      <button @click="showDebugMenu = !showDebugMenu">DEV</button>
  </div>
  ```

## 输出内容 (Output)

- 必须包含：完整的 HTML 代码块。
- 必须包含：关键业务逻辑的简要中文注释。

## 结束提示

- 代码输出后，你必须执行以下动作：
  1. **检查数据索引与定义**：统计代码中用到的所有数据字段。
  2. **更新 data-specs.md (精确更新)**：
     - **新增字段**：如果在开发过程中引入了新字段，必须在 `data-specs.md` 的对应模块中**新增该字段的完整定义**（含类型、Mock规则）。
     - **更新索引**：对于页面用到的所有字段，检查其“涉及页面索引”列。如果尚未包含当前页面文件名，请**仅将当前文件名追加到该列**，严禁修改其他无关页面的索引。
  3. **提示用户**：“m-login.html 代码已生成，data-specs.md 的字段定义与索引已同步更新。请确认代码效果。**
  4. **强制下一步**：在提示语后紧跟：“**确认无误后，我将立即为您生成配套的产品说明文档（步骤 4.2，此为必须步骤，完成后方可继续开发下一页）。**”
- **严禁**：询问用户是否需要文档，或提示用户去开发下一个页面。
