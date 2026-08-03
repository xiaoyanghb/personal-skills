# 全局规范与标准 (Global Specifications & Standards)

所有产出的代码和设计都必须严格遵守以下规范：

## 1. 设计系统与视觉规范 (Design System & Visual Specs)

为了确保样式稳定，请严格遵守以下定义：

- **重置样式 (CSS Reset)**：
  - 必须在 `global.css` 或页面 `<style>` 中包含基础重置（`* { margin: 0; padding: 0; box-sizing: border-box; }`）。
- **主色调**：
  - Primary: `#1890FF` (企业微信蓝)
  - Success: `#52C41A`
  - Warning: `#FAAD14`
  - Error: `#FF4D4F`
  - Text-Main: `#333333`
  - Text-Secondary: `#666666`
  - Text-Placeholder: `#999999`
  - Border: `#EEEEEE`
  - Background: `#F5F7FA`
- **风格**：
  - **卡片式布局**：
    - **基础卡片**：白底，圆角 12px (`rounded-xl`)，基础阴影 (`shadow-sm`)，悬浮时增强阴影 (`hover:shadow-md`) 并带有平滑过渡 (`transition-all duration-300`)。
    - **强调卡片**（如进度/统计）：推荐使用渐变背景（如 `bg-gradient-to-r from-blue-500 to-blue-600`）配合白色文字，可增加装饰性半透明圆环背景以提升质感。
  - **移动端容器**：对于 m- 开头的页面，推荐使用一个最大宽度 480px 的居中容器 (`max-width: 480px; margin: 0 auto; min-height: 100vh; background: #F5F7FA;`) 模拟手机屏幕。
- **图标**：
  - **核心原则**：**严禁使用 Emoji**。必须使用 SVG 图标（Outline/Stroke 风格）。
  - **状态指示**：利用颜色和填充状态区分业务状态（如：灰色 Outline 表示未开始，绿色 Solid 表示已完成）。

## 2. 技术栈与实现 (Tech Stack & Implementation)

- **核心框架**：Vue 3 (Composition API) + CDN引入。
- **样式方案**：
  - **Tailwind CSS (推荐)**：必须在 `<head>` 引入 CDN (`https://cdn.tailwindcss.com`)。
  - **Element Plus**：仅用于 PC/Admin 端。
  - **Vant / 自定义**：移动端建议手写 CSS 或使用 Tailwind，避免引入过重的组件库，除非必须。
- **组件库 CDN**：
  - Element Plus: CSS + JS (unpkg/jsdelivr)
  - Vue: Global Build
- 展示页面：引入 Marked.js。

## 3. 代码质量与最佳实践 (Code Quality & Best Practices)

- 数据一致性：所有页面的硬编码数据（Mock Data）必须遵循 data-specs.md 的定义，严禁同一含义的字段在不同页面使用不同命名（如禁止一处用 uid，另一处用 user_id）。
- 注释：代码中需添加必要的中文注释。

## 4. 核心不变的规范 (Core Unchanged Specs)

- 命名：移动端(m-), PC端(pc-), 管理后台(admin-)。
- 语言：简体中文。
