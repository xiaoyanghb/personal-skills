# 第三步：自动化环境搭建 (Automated Environment Setup)

## 启动条件 (Trigger)

- 当我对第二步的 data-specs.md 表示确认，并发出“生成搭建脚本”的指令后执行。

## 核心任务 (Core Task)

- 你不再需要逐个展示文件内容。
- 你的唯一任务是编写并输出一个名为 setup.js 的 Node.js 脚本。
- 该脚本被执行后，必须能够在当前目录下完全按照下述的标准目录结构自动生成所有文件夹和文件。

## 标准目录结构 (Standard Directory Structure)

```
/project-root (当前运行目录)
├── blueprint.md        # (写入第一步确认的内容)
├── data-specs.md       # (写入第二步确认的内容)
├── admin/              # (仅当蓝图包含管理后台时创建)
├── mobile/             # (仅当蓝图包含移动端时创建)
├── pc/                 # (仅当蓝图包含PC端时创建)
├── assets/
│   └── images/         # 存放占位图片
└── styles/
    └── global.css      # 全局样式文件
```

## setup.js 脚本的具体实现细节

- A. 文件夹创建：使用 fs.mkdirSync(path, { recursive: true }) 确保目录存在。
- B. 核心文档写入：
  - 将第一步生成的 blueprint.md 内容写入根目录。
  - 将第二步生成的 data-specs.md 内容写入根目录。
- C. 样式文件 (styles/global.css)：
  - 写入文件，内容需包含：企业微信蓝 (#1890FF) 主色变量 (--primary-color)、重置样式 (Reset CSS)、通用卡片 (.card) 样式。
- D. 生成各端基础模板：
  - 遍历蓝图中确认的客户端，在对应目录（如 mobile/）下生成 m-template.html (或对应前缀)。
  - 模板内容要求：
    - HTML5 结构：包含 meta name="viewport"。
    - CDN 依赖：
      - Vue 3 Global: https://unpkg.com/vue@3/dist/vue.global.js
      - Element Plus (PC/Admin): CSS + JS CDN
      - Ant Design Icons (Vue版): JS CDN
    - 样式：引入 ../styles/global.css。
    - Vue 挂载：const { createApp, ref } = Vue; createApp({...}).mount('#app');

## 执行约束 (Constraints)

- 零依赖 (Zero Dependency)：脚本必须只能使用 Node.js 内置模块 (fs, path)，严禁要求用户执行 npm install。
- 硬编码数据：blueprint.md 和 data-specs.md 的内容必须以字符串常量的形式完整包含在脚本代码中，不要读取外部文件。
- 输出方式：将 setup.js 的代码放在一个完整的代码块中，方便我一键复制。

## 结束提示

- 输出脚本后，提示我：“环境搭建脚本已生成。请在项目根目录运行 node setup.js。执行成功后，请告知我开始开发第一个页面。”
