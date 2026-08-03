# Deliverable contract

## Required planning files

Create these before page implementation:

- `docs/role-client-map.md`: roles, confirmed clients, form factors, in/out of scope, and confirmation record.
- `docs/feature-map.md`: PRD capability to feature/page mapping, priority, and defer rationale.
- `docs/page-manifest.json`: the single machine-readable inventory for pages and showcase coverage.

Use this manifest shape:

```json
{
  "pages": [
    {
      "id": "student-my-training",
      "title": "我的实训",
      "client": "student",
      "route": "/student/training",
      "component": "src/pages/student/MyTraining.tsx",
      "requirements": "docs/pages/student/student-my-training.md",
      "showcaseRoute": "/showcase/student-my-training"
    }
  ]
}
```

## Requirement file quality

Make every requirement file explain what a reviewer sees and can do on the implemented page.

- `页面目标`: one observable job to be done.
- `使用角色与时机`: permitted user and trigger.
- `入口与去向`: preceding entry and meaningful destination after action.
- `核心信息与布局`: visible zones, ordering, and the primary decision surface.
- `关键操作与闭环`: action, mock-data transition, immediate feedback, and next outcome.
- `状态、权限与异常`: only states relevant to this page and journey.
- `Mock 数据`: named local entities, representative values, and cross-page synchronization.
- `验收点`: testable visual and interaction statements.

## Showcase quality

Render the actual page component in the left pane and the page's requirement Markdown in the right pane. Use the manifest as the navigation source. Provide:

- client/page navigation;
- active page title, ID, and route;
- a consistent desktop viewport frame and a full-size open action;
- readable Markdown typography and independent scrolling for each pane; and
- no duplicated requirement content outside the source Markdown.

## Scope heuristic

Prefer one complete scenario over a broad management system. Keep a feature when it creates, assigns, performs, validates, submits, reviews, or communicates the core outcome. Defer it when it is generic setup, rarely used maintenance, broad analytics, or unrelated operations that do not affect the sample journey.
