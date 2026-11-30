# 架构决策记录（ADR）

本目录记录 bytedepth 的架构决策，随 Git 历史和对应 PR 一起评审。

## 编号与状态

- 编号递增：`ADR-0001`、`ADR-0002`……；文件名为 `NNNN-kebab-title.md`。
- 从 [0000-template.md](0000-template.md) 创建新记录。
- 状态为 **Proposed**、**Accepted**、**Deprecated** 或 **Superseded**。替代既有决策时保留旧 ADR，并互相链接以维持可追溯性。

## 流程

1. 写设计 spec 前，先判断决策是否影响模块边界、外部接口或长期约束，或是否存在不易回退的方案取舍。
2. 项目所有者确认是否需要 ADR。
3. 需要时，先写 ADR，再写 spec；ADR 随同实现 PR 评审，不得事后补录。

小改动可只在提交信息和 PR 描述中说明。

## 索引

| 编号                                                           | 标题                                              | 状态       | 日期       |
| -------------------------------------------------------------- | ------------------------------------------------- | ---------- | ---------- |
| [ADR-0001](0001-published-post-driven-rss.md)                  | 由已发布文章状态动态生成 RSS                      | Proposed   | 2026-09-08 |
| [ADR-0002](0002-staging-integration-test-boundary.md)          | 将跨进程测试固定为 staging 集成测试               | Accepted   | 2026-09-10 |
| [ADR-0003](0003-observable-isolated-delivery-pipeline.md)      | 可观测且隔离的交付流水线                          | Superseded | 2026-09-12 |
| [ADR-0004](0004-shared-staging-chromium.md)                    | 共享 staging Chromium 运行时                      | Accepted   | 2026-09-13 |
| [ADR-0005](0005-pinned-maven-runtime.md)                       | 固定跨环境 Maven 运行时                           | Accepted   | 2026-09-13 |
| [ADR-0006](0006-unified-release-pipeline.md)                   | 统一多项目发布流水线                              | Superseded | 2026-09-13 |
| [ADR-0007](0007-release-readiness-metadata-gate.md)            | 将发布变更记录前置为 staging 硬门禁               | Proposed   | 2026-09-15 |
| [ADR-0008](0008-production-entry-and-staging-preview-route.md) | 统一生产远程部署入口与 staging 预览路由           | Proposed   | 2026-09-16 |
| [ADR-0009](0009-tiered-view-log-retention.md)                  | 分层保留访问统计并由 Spring 定时归档              | Accepted   | 2026-09-18 |
| [ADR-0010](0010-post-content-version.md)                       | 将文章内容版本号存储在文章主表                    | Accepted   | 2026-09-20 |
| [ADR-0011](0011-rendered-text-annotation-anchors.md)           | 批注使用阅读页渲染文本作为锚点                    | Superseded | 2026-09-21 |
| [ADR-0012](0012-page-navigation-over-partial-replacement.md)   | 文章级导航使用完整页面导航而非局部替换            | Proposed   | 2026-09-22 |
| [ADR-0013](0013-opt-in-code-block-enhancements.md)             | 代码块增强采用显式启用且保持普通代码块兼容        | Superseded | 2026-09-22 |
| [ADR-0014](0014-unified-code-block-component.md)               | 所有顶层代码块统一使用可展开代码组件              | Accepted   | 2026-09-23 |
| [ADR-0015](0015-obsidian-codeblock-metadata-compatibility.md)  | 兼容 Obsidian Codeblock Customizer 的代码块元数据 | Accepted   | 2026-09-23 |
| [ADR-0017](0017-native-edge-lifecycle-for-test-slot.md)        | native edge 与 E2E test slot 解耦生命周期         | Proposed   | 2026-09-25 |
| [ADR-0020](0020-single-native-production-runtime.md)           | 单一宿主机原生生产发布与回退                      | Accepted   | 2026-09-26 |
| [ADR-0021](0021-local-quality-release-platform-agent.md)       | 本地质量门禁与 release-platform Host Agent 分工   | Superseded | 2026-10-04 |
| [ADR-0022](0022-pr-candidate-staging-before-merge.md)          | PR 候选先 staging 验收再合并并提升同一制品        | Accepted   | 2026-10-04 |
| [ADR-0023](0023-reading-history-event-projections.md)          | 以阅读事件驱动个人阅读历史投影                    | Accepted   | 2026-10-07 |
| [ADR-0024](0024-versioned-annotation-selectors.md)             | 阅读批注采用版本化文字锚点与独立定位状态          | Accepted   | 2026-10-16 |
| [ADR-0025](0025-react-native-mobile-reader.md)                 | React Native 独立阅读客户端与移动接口边界         | Accepted   | 2026-10-22 |
| [ADR-0026](0026-standard-library-project-tools.md)             | 使用 Python 标准库收敛项目工程工具                | Accepted   | 2026-10-25 |
| [ADR-0027](0027-bounded-oidc-session-recovery.md)              | 后台静默认证与十分钟网页会话                      | Accepted   | 2026-11-05 |
| [ADR-0028](0028-versioned-project-template.md)                 | 使用版本化模板同步工程骨架                        | Accepted   | 2026-11-30 |
