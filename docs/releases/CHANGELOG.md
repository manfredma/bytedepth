# Changelog

本文件同时记录开发中的 `## Unreleased` 和正式发布版本。候选构建前，用户可见、运行时、部署或配置变更记录在非空且分类明确的 `Unreleased`。版本、制品、验收和发布记录由 release-platform 管理；本仓库不创建发布 Tag。格式参考 Keep a Changelog，版本号遵循 Semantic Versioning。

## Unreleased

## [v2.39.0] - 2026-11-30

### Changed

- 接入版本化工程模板，共享架构测试及本地工程工具，保留项目专属告警策略和质量门禁。

## [v2.38.0] - 2026-11-05

### Added

- Hearth 已登录时，ByteDepth 公开页可在后台自动完成 OIDC 认证，包括首次访问；保留原地址，静默失败继续匿名浏览，并提供跨标签页冷却、超时及退出抑制。
- staging 优先在真实应用上执行桌面与移动浏览器后台认证专项，两组认证及通用回归全部通过才生成 E2E 证据。

### Changed

- 网页 Session 空闲时长缩短为 10 分钟，原生移动 API 的既有会话时长保持不变。

## [v2.37.0] - 2026-11-01

### Changed

- 将网络地图入口移动到公共导航的“关于”子菜单。

## [v2.36.0] - 2026-11-01

### Added

- 后台访问趋势增加累计、同期增幅和峰值汇总，以及九列倒序明细，兼容小时、日、月与窄屏滚动；未来时段显示缺失值，汇总按已开始时段对齐比较。

## [v2.35.1] - 2026-10-25

### Changed

- 工程操作入口进一步收敛至 10 个，Node 实现通过单一分派入口调用；移除无已知消费者的证书包装器，保留 Host 证书子命令与续证回调。
- 自有脚本、插件及 JS/TS 代码的说明性注释统一使用中文，上游来源与机器指令保持原样。

## [v2.35.0] - 2026-10-25

### Changed

- 将项目工程脚本收敛为标准库工具包和统一测试入口，保留质量门禁与 Host Agent 发布边界。

### Fixed

- 工程检查拒绝重复用例及无效计数；格式化排除父目录软链接绕行；失败时回收完整进程组，并保持共享 Maven 目录权限和既有 Host 路径。

## [v2.34.2] - 2026-10-24

### Fixed

- 启用 Hearth 时网页登录直接进入 Hearth 认证页面；本地仅展示待审核、封禁或认证失败结果，修复仍显示本地密码表单及统一登录按钮重叠的问题。staging 门禁新增默认登录跳转检查，移动端登录保持不变。

## [v2.34.1] - 2026-10-24

### Fixed

- staging E2E 在隔离测试前及恢复后检查实际应用的 Hearth 授权入口、环境、客户端、回调和 PKCE，阻止 OIDC 未启用却因本地登录测试通过而进入验收。
- Hearth 登录转换为本地身份后仍保留服务端退出所需的协议身份；开启 OIDC 时退出继续清理本地记住我 Cookie。

## [v2.34.0] - 2026-10-23

### Added

- 接入可选的 Hearth OIDC 统一认证；首次 Hearth 登录创建等待审核的 bytedepth 本地身份映射，业务角色、权限和数据授权仍由 bytedepth 自己维护。

## [v2.33.1] - 2026-10-23

### Added

- Android 正式包固定生产接口、ByteDepth 名称与独立包名，与 staging 试用包数据隔离；首个正式版经授权继续 Mac 持久证书签名、APK 直接分发。

### Fixed

- 原生配置与客户端接口共用受信环境映射，拒绝正式/试用身份混用；保持已验证的 release 裁剪取舍，生产包排除 staging 测试组件。

## [v2.33.0] - 2026-10-23

### Added

- 增加独立 Android 阅读客户端与移动 JSON API：游客阅读、自动缓存、本机续读和匿名评分；登录复用网站账号，互动在线提交。客户端代码位于 `apps/mobile/`，首发以签名 APK 小范围试用。

### Changed

- 首版 Android 试用经授权改由 Mac 持久测试证书签名；保留九项真实 staging 设备验证，Linux 自动化交付延后。夹具助手复用已安装 Mac Chrome。

- Android 构建复用项目已有 Java 25；本机发布包、测试包与升级包构建已验证，不再要求另装 JDK17。
- Agent 任务指南补充主线优先、阻塞证据、现有工具链验证与 backlog 取舍规则，并由现有文档检查保护规则及导航。

- 移动端关闭云备份及设备迁移，历史和续读仅保留本机；新增独立移动质量检查和原生构建输入互斥校验。

### Fixed

- Android 各页面按网站 default / midnight 主题统一品牌导航、背景、列表、按钮、表单与阅读面板；移除重复品牌和空栏目，替换 Expo 占位图标，支持同签名覆盖安装。
- 阅读器重排滚动保持原精确字符锚点，避免横竖屏切换后续读位置被覆盖；列表限制标题与摘要行数，保证长搜索结果仍可点击。
- 被动 SVG 图片忽略无视觉作用的 role/aria 元信息，避免本站图标被误判为无法缓存，原始摘要和危险属性拒绝规则保留。
- 首版 release 暂停 R8 裁剪与资源收缩，避免独立 AndroidTest 的共享运行库被删除；设备用例等待真实 UI、缓存与位置持久化，并显式核对清理后的数据库版本。

- 阅读器深色模式使用主题代码颜色并清除浅色文字阴影与背景，保证语法高亮、普通代码块和行内代码在切换主题后仍可辨读。
- 自动缓存支持文章中的 draw.io SVG 图表及内嵌图片；保留资源原始摘要，校验并归一化被动图像，避免 SVG 被误判为不可保存或在设备端无法解码。
- staging 依赖指纹覆盖全部 reactor 模块 POM、Maven 配置及 wrapper，避免模块新增依赖时复用旧缓存并导致离线集成测试失败。
- 格式检查排除移动端 Expo 配置及原生生成目录，避免完整质量检查在第二次运行时误检上次生成物。
- 修复 staging 集成与 E2E 配置中的 Redis Session 命名空间绑定，确保 Boot 4 使用各测试槽独立的会话前缀。

## [v2.32.0] - 2026-10-22

### Added

- 阅读历史页增加当前浏览器的无痕阅读开关，暂停新增个人阅读记录和站点访问统计，保留已有历史。
- 验证链接与请求头支持 Agent、Codex 内置浏览器及 Obsidian 同步主动声明验证流量；验证模式保留 30 分钟，手动无痕模式使用浏览器会话偏好。

### Changed

- 阅读历史页重整层级和留白，以滑动开关、状态标记和动态说明明确区分无痕开启与关闭，适配手机与各主题。
- 统一排除可识别的 Codex、Obsidian 与验证请求，不写访问分析及阅读进度，不影响内容访问；默认 E2E 携带验证标记，统计专项用例独立验证普通访问。

### Fixed

- 清理 Java 空值分析、泛型、弃用 API 和未使用变量告警，保持分类筛选行为与现有测试语义；忽略本机 VS Code 工作区设置。

## [v2.31.4] - 2026-10-19

### Fixed

- 正文远处图片改为浏览器原生按需加载、异步解码，保留首段图片及时加载、原图地址、宽度与灯箱交互。
- 共享导航在正文解析前初始化，避免首次访问时大图和高亮脚本延迟手机菜单收起、推动正文跳动。

## [v2.31.3] - 2026-10-19

### Fixed

- 已接受的搜索任务遇到一次状态读取超时时，在原等待期限内重新查询同一任务；不重发写入，持续超时、中断和失败终态仍阻断操作。

- 公共指纹静态资源允许长期缓存，字体与图标纳入内容版本；未指纹化资源重新验证，HTML、私人接口、错误响应与 Service Worker 更新入口继续禁止缓存。Service Worker 按新指纹获取新内容，固定 URL 在线更新并清理旧缓存。
- 无 Mermaid 图表的文章不下载图表运行时，公共页面复用本地字体，开启文本与 SVG 传输压缩，减少首次访问下载量和外部请求等待。

### Changed

- staging E2E 失败时在销毁测试槽前采集搜索依赖的资源、重启、健康延迟与任务终态，过滤凭据和文档详情，并保留原始失败门禁。

## [v2.31.2] - 2026-10-16

### Added

- 正文渲染提供版本化的纯内容片段模型与确定性摘要，排除代码工具栏、行号和脚注导航，并增加跨 Java/浏览器共享的文本与 HTML 回归样本。
- 增加不可变正文快照、批注请求幂等记录和按目标版本隔离的定位缓存；历史锚点保留迁移基线，依据不足时仅创建者可见，普通评注编辑不能覆盖原始引用与锚点。

### Fixed

- 文章纯数字路径继续保留旧 ID 跳转；自动生成或新建时手填的纯数字 slug 加 `post-` 前缀后检查唯一性，手工修改在 Web 与应用端口统一拒绝纯数字 slug，避免中文加时间戳标题生成不可访问链接；保留原隐私 E2E 输入并补领域、应用、HTTP 单测与第八项严重变异。
- Service Worker 只缓存明确的公共静态资源，批注及其他动态接口始终直达网络，避免正文更新后继续读取旧定位或切换身份后重用私有响应；清除旧缓存，含身份与 CSRF 的 HTML 不再离线保存，断网显示中性离线页。新增真实 worker 单测与第七项严重变异拦截。
- 手机保留划线评论入口，复用底部评论面板查看、编辑未定位评注，避免原文删除后虽保留数据却无法访问；手机列表采用普通流布局。
- Prism 重建 token、Mermaid 异步成功或失败后重新核验批注范围；图表保留可复制源码，图片与折叠变化只更新几何位置，销毁后的请求和渲染结果不能污染新页面。

- 正文更新保留原始批注与引用，以不可变版本重新定位；发布、置顶和删除文章共用文章行锁，避免元数据保存覆盖并发更新的正文。
- 批注创建核验页面版本、原文、上下文及片段，按请求标识避免重复创建；旧页面与无效定位信息明确拒绝，前端保留失败评论输入。
- 前端只绘制核验通过的当前范围，未定位评注保留原引用，未定位纯划线放入默认折叠入口；连续重试与重复初始化不会重复添加记录和按钮监听器。

### Changed

- staging E2E 整次运行复用一次真实管理登录，访客身份继续隔离；发布表单读取实际 CSRF 字段，脚注改用版本化批注协议。日志策略仅放行 Tomcat 默认随机数播种完成、耗时 101–999ms 的精确诊断（TD-0006），未知警告及一秒以上耗时仍阻断。
- 新客户端以版本化锚点提交，旧客户端缺少协议字段时返回 422 并要求刷新；历史依据不足的记录仅创建者可见，不自动重新公开。回退须冻结批注写入并保留新数据，禁止恢复旧自动删除重算器。
- 单测门禁核对 46 组场景的实际执行、新报告与自有脚本全覆盖，并以八类行为变异检查严重回归；本地交付边界检查区分静态 staging 契约测试与外部执行，Agent 发布说明统一指向 canonical API，创建候选前校验本地与 PR 完整 SHA 一致。

- Agent 指引补充长任务的需求与验收追踪、会话恢复、范围变更和有证据的诊断重试规则，并扩展本地文档规则检查。

## [v2.31.1] - 2026-10-15

### Fixed

- 文章默认使用单一本地常用语言高亮包，补齐 C/C++、Rust、Coq、Scheme/Racket、YAML 等笔记已有语言；保留 Go 等现有支持、语言别名和未知语言纯文本回退，并增加生成物一致性与桌面/手机主题高亮回归。

### Changed

- 导航副标题与首页轮播品牌口号更新为“复杂之下，皆有脉路”，保留首页“记录系统，理解复杂”标题。

## [v2.31.0] - 2026-10-14

### Added

- 文章支持 Markdown 命名脚注和 Obsidian 行内脚注，提供自动编号、文末说明及双向跳转；脚注样式适配桌面、手机和前台主题。

### Fixed

- staging 依赖预热保持私有日志的写入所有权，并同时检查命令与日志采集退出码，避免临时文件权限错误被成功的 Maven 命令掩盖、空日志绕过 WARNING 过滤。
- 正文与批注文本共用 Markdown 扩展和 HTML 安全过滤，防止脚注编号及列表空白导致编辑后的批注错位；摘要与搜索正文不再残留脚注语法。

## [v2.30.6] - 2026-10-14

### Removed

- 移除已完成字体导入的一次性生成脚本，继续维护仓库内的字体文件与 CSS，并清理脚本清单中的失效记录。

## [v2.30.5] - 2026-10-14

### Changed

- 手机菜单调整为全宽搜索、两列导航、共用工具行和分组账号操作；菜单按钮增加图标与展开/收起文字，修复“写文章”按钮内边距被基础样式覆盖的问题。
- 首页文章、主题和项目统计增加可点击入口，主题定位按分类浏览；无主推文章时移除推荐占位区与重复分界线，直接衔接最近更新。

## [v2.30.4] - 2026-10-14

### Fixed

- 搜索全量核对及共享标签、专栏批量变更统一每 100 篇提交索引更新与删除，并等待批次终态，修复生产数百篇文章逐篇等待造成的 504；补 1000 篇离线任务数回归和真实 staging 请求预算检查。

## [v2.30.3] - 2026-10-14

### Fixed

- 文章删除、slug、标签和专栏变更统一同步搜索索引；共享标签变更和专栏删除刷新受影响文章，修复搜索命中已删除文章或指向旧地址的问题。
- 全量搜索 reindex 清理已删除、草稿和不存在的残留文档，保留索引设置；索引写入与删除检查异步任务终态，失败或超时不再误报成功。
- 搜索展示按数据库当前发布状态和 slug 校验结果，并补齐生命周期、共享元数据、任务失败与 staging 真实索引回归测试。

## [v2.30.2] - 2026-10-14

### Fixed

- 匿名阅读历史没有有效文章标识时直接显示空态、不请求元数据接口，避免缺少必填 `slugs` 造成 500 和错误日志；保留本地历史与非空查询流程，加入单测、100% 前端覆盖率和桌面/移动 staging E2E 回归。

## [v2.30.1] - 2026-10-14

### Fixed

- 文章长代码框采用固定宽度、主题配色的原生滚动轨道和滑块，修复 Chromium 中仅滚动时才显示、难以发现剩余代码的问题；短代码不显示无用纵向轨道，保留 30 行上限与完整复制，其他引擎使用标准配色回退。
- staging 的 Playwright Chromium 移除无头模式默认隐藏滚动条的参数，使原生轨道可见性与宽度断言对应真实用户显示状态；加入离线配置加载回归，不放宽 E2E 断言。

## [v2.30.0] - 2026-10-14

### Changed

- 文章统一代码框的内容区最多展示 30 行，超过后内部纵向滚动；行号同步滚动，保留完整复制、横向滚动、展开/收起与 Tab 行为，不叠加视口高度限制。

## [v2.29.3] - 2026-10-14

### Fixed

- 修复平台构建遗漏应用版本属性导致 `/version.version` 显示 `unknown` 的问题；新制品使用当前候选已冻结的发布版本，保留真实 Maven 构建版本、完整 SHA 和构建时间。

## [v2.29.2] - 2026-10-14

### Fixed

- 登录用户的阅读事件上传补齐 CSRF 请求头，修复事件被 403 拒绝而阅读历史为空的问题；保留匿名历史仅在浏览器存储、不自动迁移的边界，并增加上传与服务端安全回归测试。
- 删除交接文档检查中的固定主机 IP 断言，修正本地版本准备脚本被误判为部署入口的问题；加入 fixture 回归，保留完整 SHA 和仓库不直接部署的边界检查。

### Changed

- 明确本仓库 Agent 默认交付至 staging 验证完成后等待人工验收；本任务明确免人工验收时，全部门禁通过后继续生产发布。常规提交、推送与 PR 无需逐步请示，真实阻塞须明确报告，并将开发交付规则检查纳入本地质量入口。

## [v2.29.1] - 2026-10-13

### Fixed

- 搜索输入框允许在窄屏 flex 布局中收缩，避免 Linux Chromium 的默认最小宽度将 320px 页面撑宽。
- 版本说明中的长代码块在自身区域横向滚动，避免 320px 手机页面被撑宽；保留完整代码内容及 E2E 溢出断言。
- staging E2E test-slot 服务使用与实际 app 和项目发布目录一致的 ubuntu 身份，避免私有 release 目录导致 CHDIR 拒绝；不放宽目录权限。
- E2E runner 优先读取 staging Host Agent 基础设施提供的通用测试账号环境，保留项目登录实现和全部测试用例；拒绝不完整的共享凭据。
- staging runner 从项目私有测试配置读取已有测试槽凭据引用，保留显式环境注入优先级与签名任务身份，避免依赖 Host Agent 全局环境中的项目变量。
- staging runner 在已持有的平台锁内复用依赖准备入口；bootstrap 读取本候选 source snapshot，依赖准备成功后才刷新 runtime manifest，防止旧工作目录/旧依赖记录阻断实际测试。

- staging integration/E2E runner 接入统一 Host Agent 契约，严格绑定候选完整 SHA、部署源快照、制品 digest 与当前 attempt；复用外层测试锁并从实际测试报告拒绝零用例成功，避免版本探针或旧 checkout 被作为测试通过依据。

## [v2.29.0] - 2026-10-12

### Changed

- 公共页头在窄屏统一为品牌左对齐与可展开菜单，导航、完整搜索和权限操作分行排列，支持 Esc 关闭与宽窄屏切换；导航字号自隔离，RSS 使用主题颜色。
- 首页窄屏移除标题前的装饰图区域，收敛标题字号与首屏留白，并让内容左边界与品牌对齐。

### Fixed

- 本地发布就绪门禁兼容平台版本准备生成的 Changelog；保留显式错误 Tag、回滚与版本规则的拒绝检查，修复版本准备测试脚本格式。
- 阅读历史页补齐公共主题资源，消除共享页头顶部和左右的浏览器默认 8px 空隙，并初始化主题切换；公共模板资源检查改为自动枚举，移动端 E2E 增加阅读历史及页头三边贴边断言。

## [v2.28.0] - 2026-10-11

### Changed

- `/version` now distinguishes the business release `version` from the Maven `buildVersion`, while retaining commit and build-time provenance; native artifact validation passes the same application version into Spring Boot build-info.

## [v2.27.0] - 2026-10-10

### Added

- 新增文章阅读历史与个人阅读摘要：登录读者通过服务端事件投影长期保存，未登录读者仅在当前浏览器本地保留最近 1,000 篇文章记录。

### Changed

- 首页改为真实数据驱动的编辑部入口，支持后台主推文章、推荐理由、推荐阅读和动态空状态；公共页头统一品牌 slogan 与视觉样式。
- 首页发现流按最近 7 天阅读量进行时间衰减排序（半衰期 3 天），并保留历史访问量作为低权重兜底；首页 hero 标题收敛为更克制的展示字号。
- 公共页头改为宽版工具分区布局，将 RSS、搜索、主题和认证操作隔离，避免窄宽度下相互重叠。
- Quality execution is consolidated into the local pre-PR gate and release-platform Host Agent; the repository no longer runs a GitHub Actions quality workflow.
- AI Agent 修改代码后由 PR 合并，release-platform 使用完整 commit SHA 完成构建、staging 验收和 production 提升；项目仓库不再提供发布脚本。
- 新增 `scripts/prepare-release.sh`，在创建 release-platform candidate 前将 `Unreleased` 固化为 minor、patch 或显式指定的正式版本。

### Fixed

- 修复公共主题未重置浏览器默认 `body` 外边距，避免页头在公共页面出现边缘留白。

### Removed

- 删除项目侧 staging/production 发布、远程发布、生产验证及其专用契约测试；统一由 release-platform 的 Host Agent 执行。

## [v2.26.5] - 2026-09-30

**Tag**：`v2.26.5`
**回滚基线**：`v2.26.4`

### Fixed

- 修复公共页面中无分隔长文本撑开文档、导致手机端页头可横向移动的问题；公共基础主题现在统一断开长词，文章代码块仍保留内部横向滚动。

## [v2.26.4] - 2026-09-27

**Tag**：`v2.26.4`
**回滚基线**：`v2.26.3`

### Changed

- staging checklist 纳入此前未执行的生产运行时、测试槽资源隔离、计时证据、日志归档与 checklist 自身契约检查。
- 将当前 native staging 主机统一为 129.211.6.82；发布默认目标、证书来源和运维文档同步更新，124 明确标记为旧环境。
- staging 安装入口统一退役旧网页部署 socket 与历史 bytedepth NFS 资源；E2E test-slot 将预期 SIGTERM 退出识别为正常结束，避免成功验证后留下 failed systemd 状态。

### Removed

- 移除后台网页部署 API、按钮和 Unix socket 部署通道，运维页保留只读监控与白名单查询；Flyway V26 删除旧部署权限及角色关联，native 安装器会退役遗留 socket。
- 删除旧双机 NFS 图片初始化脚本；native 安装器会撤销 bytedepth 专属旧 NFS export 和 mount，但保留共享 NFS 服务。
- 删除已无引用的旧 Nginx 部署模板，并清理 ADR 与归档方案中将容器/Compose 部署误写为现行方式的内容。

## [v2.26.3] - 2026-09-27

**Tag**：`v2.26.3`
**回滚基线**：`v2.25.15`

### Fixed

- 修复现役回退 JAR 的早期 manifest 缺少 `application_version`、导致发布在任何服务变更前拒绝的问题；回退校验只在 Tag、路径、commit 和 JAR SHA 均一致时从 Tag 推导版本，新制品继续要求完整 manifest。

## [v2.26.2] - 2026-09-27

**Tag**：`v2.26.2`
**回滚基线**：`v2.25.15`

### Fixed

- 修复现役生产配置使用带历史命名空间的 root/port 键、导致 native 发布预检错误判定配置缺失的问题；现在会在停止任何服务前解析并规范化到 `ubuntu` 所有的 canonical 配置文件。

## [v2.26.1] - 2026-09-27

**Tag**：`v2.26.1`
**回滚基线**：`v2.25.15`

### Changed

- 生产发布收敛为单一 native 路径；首轮升级统一现役 unit、配置与 release 路径，持久数据保持原位，并自动修复 current 软链接。
- 项目部署脚本、配置、发布物、日志和测试资源统一由登录用户 ubuntu 持有；自动检查拒绝 root 所有的项目资源。

### Fixed

- 修复生产发布入口依赖已退出运行环境的问题；新版本失败时恢复上一版 JAR、重启应用并 reload edge 与公网 Nginx。

## [v2.26.0] - 2026-09-26

**Tag**：`v2.26.0`
**Commit**：由本次 release:prepare 冻结
**部署**：收录 v2.25.15 之后的 Nginx PID 隔离、版本页布局修复和冻结候选 Changelog 门禁。
**回滚基线**：`v2.25.15`

### Changed

- 冻结候选门禁现在要求正式版本说明完整且 `Unreleased` 为空，避免已部署内容再次列为待发布。
- Production native Nginx now includes project-owned `/etc/nginx/conf.d/*.conf` routes, allowing sibling services to add routes without replacing the shared ingress configuration.

### Fixed

- 修复 staging native edge 使用共享 Nginx PID 路径、可能影响同机服务的问题；安装器会创建 ubuntu 所有的 PID 目录，staging/production Nginx unit 声明各自 PIDFile 并通过所属主进程 reload/stop，staging 部署会在 edge 或公共 Nginx 操作失败时阻断并回滚。
- 修复移动端版本页因长英文单词横向溢出，以及浏览器默认 body 外边距造成的页面边缘留白；长文本现在会在必要处换行。
- 修复 staging 候选制品上传受共享 `/tmp` tmpfs 空间/配额影响失败的问题；现在使用按 SHA 隔离的 `/var/tmp/bytedepth-staging-<SHA>`，并在上传前按 JAR 与 manifest 大小预检可用空间。
- 修复 staging 集成测试 runner 在 `verify` 中重复运行 Surefire 单元测试、导致测试 fork 在多项目主机内存紧张时触发 global OOM 的问题；profile 现在跳过 Surefire、只运行最大堆 512 MiB 的 Failsafe `*IT`，并增加停 app 前后的内存门槛与 Spring Test context cache 限制。
- 修复 staging E2E 只检查 Playwright stdout、漏检 test-slot systemd journal WARNING 的门禁缺口；E2E evidence 现在要求两路日志都通过 warning policy。

## [v2.25.15] - 2026-09-26

**Tag**：`v2.25.15`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：将生产运行时迁移为原生 systemd green 服务栈，包含 edge、公网 Nginx 与数据服务，并完善 staging 集成/E2E 隔离；同时修复 v2.25.14 首次部署失败后的回滚。
**回滚基线**：`v2.25.2`

**发布记录更正**：补全随本版本部署、原先遗漏在 `Unreleased` 的变更。

### Changed

- 修复发布例外契约测试继承外层跳过开关、导致正常 evidence 拒绝用例失真的问题；测试现在显式隔离该环境变量。

- 发布脚本支持项目所有者对“仅生产部署迁移脚本、不影响应用运行时”的紧急修复显式跳过远程 staging 集成/E2E；仍强制执行本地发布清单、静态契约、覆盖率、不可变 Tag 和生产 green 切流前检查，不允许伪造 staging evidence。

- 清理误提交的 agent 工作产物，发布包和项目知识库不再包含会阻断发布门禁的临时报告。

- 运行时部署迁移为宿主机原生 systemd 服务，应用通过不可变 JAR、SHA256 manifest 和原子 `current` 软链接发布；staging/生产不再依赖容器运行时。

- staging 集成测试和 E2E 使用 `staging-it`/`staging-e2e` Spring Profile 及按 `run_id` 隔离的 MySQL、Redis、Meilisearch 和图片资源，测试结束后自动清理并恢复 staging 应用。

- 发布 evidence 增加 `runtime_mode`、`run_id`、测试资源 manifest SHA 和 cleanup 结果，旧格式 evidence 不再可用于创建 Release Tag。

### Fixed

- 回滚只停止已安装的 green systemd unit；缺少尚未安装的公网 Nginx unit 不再阻断旧 Docker 入口恢复。

- 将生产公网 Nginx 纳入 native green 完整迁移：旧 Docker Nginx 配置保持不动，切流先停止旧入口切断流量，再停止蓝应用并重新执行最终数据导入，最后启动独立的 native 公网 Nginx；失败时停止新服务、启动旧 Docker Nginx 和蓝应用回退，避免 bind mount inode 和旧路由修改造成 502。

- 修复合并主分支脚本只写入 `FETCH_HEAD`、未创建候选分支 remote-tracking ref，导致质量通过后合并流程错误中止的问题；现在显式更新 `origin/<branch>` 并由契约测试锁定。

- 修复生产 native green 切流仍依赖旧 Docker Nginx reload 的问题；新公网 Nginx 使用独立 systemd unit、配置和临时目录，启动前执行 `nginx -t` 并校验 green 版本。

- 修复生产 native green final-sync 清空 MySQL、Redis、Meilisearch 数据目录时误删 Redis/Meilisearch 渲染配置、导致数据同步完成但绿色服务无法启动的问题；清理后会重新安装并渲染完整 native 服务栈，并由回归契约检查固定该顺序。

- 修复生产 native green 安装器未验证目标主机 Java 25、导致 systemd 使用不存在的固定路径并在切流前失败的问题；安装器现在会准备并验证 Java 25，并用实际解析路径渲染应用服务。

- 修复生产 native green edge 以 `ubuntu` 运行时仍依赖 root 默认 Nginx 临时目录的问题；现在 body、proxy 等临时目录都位于 green root 并由 `ubuntu` 创建，避免 `nginx -t` 在 Docker blue 仍健康时阻断 native 预检。

- 修复 staging 制品上传失败后远端临时 JAR 目录未清理的问题；上传失败和远程安装结束都会删除按候选 SHA 命名的临时目录，避免 `/tmp` 累积旧制品耗尽 tmpfs。

- 修复生产远程发布脚本将生产主机 SSH key 错用于 GitHub 拉取、版本解析正则多转义一层导致合法 Tag 被误判，以及本机重复 fetch 不可变 Tag 引发 pack 解包失败的问题；生产 key 现在只用于 175，本机直接使用已校验 Tag。

- 修复 staging 集成测试和 E2E 清理后只恢复 native app、未恢复内部 edge，导致多服务宿主机共享 Nginx 仍运行但公网 upstream 失效的问题；即使 teardown 已先启动 app，外层 runner 也会无条件恢复并验证 edge。

- 修复 native edge 与正式 app 绑定生命周期导致 E2E test slot 启动后公网入口 502/健康检查无超时卡住的问题；edge 现在只依赖 app 的启动顺序，E2E 槽位可复用同一内部 edge。

- 修复 edge 已保持 active 时 staging app 重启的就绪竞态；测试清理会先等待 app 的 HTTP `/version`，再等待 edge 的 18081 `/version`，避免把短暂 502 记录为清理失败。

- 修复 129 云主机不支持公网 IP hairpin 导致 native E2E 健康探测超时的问题；E2E 仍使用公网 staging URL，但本机 curl 和 Chromium 仅将该域名解析到本机共享 Nginx，不绕过真实 TLS/Host/edge 链路，也不影响同机其他服务。

- 补齐 staging 共享 E2E runtime 的 Playwright ffmpeg：bootstrap 现在安装并将其版本纳入 manifest，集成测试/E2E 在缺少录制运行时前 fail-fast，避免 34 个用例在 browser context 创建阶段统一失败。

- 修复 staging 测试槽在 Redis 业务库为空时将 `redis-cli --raw` 的空行误判为非法快照的问题。

- 修复 staging native app 重启后 edge 被 systemd 停止、导致部署阶段直接 reload 失败的问题。

- 修复 MySQL 8.4 `SHOW GRANTS` 账户名格式与 staging 测试槽预期不一致，导致合法的单数据库授权被错误拒绝的问题。

- 修复 staging 测试槽使用隔离 MySQL 用户连接时遗漏 native 端口、错误回退到 3306 的问题。

- 修复 staging 集成测试在低内存宿主机上仍启动 Maven、导致远程 SSH/HTTPS 无响应的问题；runner 现在在停止 app 前检查至少 256 MiB，并在启动 Maven 前确认至少 512 MiB 可用内存。

- 为 native staging MySQL、Redis、Meilisearch 和 edge 增加 systemd 内存上限，并为 Redis 增加 64 MiB `maxmemory` 保护，避免中间件无限消耗共享宿主机内存。

- 修复 native 中间件重启后的 MySQL 端口就绪竞态，以及数据库备份失败被错误记录为通过的问题；部署现在等待 MySQL 真正可连接，并显式阻断备份错误。

- 修正 staging 集成测试把含有基线文章的 fixture 误当成空库的问题，避免合法的既有文章导致仓储排序用例失败。

- 修正 staging 隔离测试 fixture 校验器误拒绝 Flyway `V1__...sql` 脚本名的问题，避免合法 schema history 被误判为生产库限定表名。

- 约束 staging 隔离 fixture 的 DDL 外键顺序，避免外键引用尚未创建的表导致 fixture 导入失败。

- 修正 native MySQL 与 Meilisearch 的 systemd 运行契约，固定 MySQL 大小写表名模式、运行目录和 Meilisearch 工作目录，避免重启后因环境漂移启动失败。

- 修正 native 主机初始化后的项目文件归属：代码工作区、`.git`、发布目录、JAR、配置、日志和测试资源统一交给 `ubuntu`，服务进程仅通过服务组写入数据，避免 staging 部署因 Git ownership 或 `.git/FETCH_HEAD` 权限失败。

- 修正 staging 项目文件归属校验，统一验证 `ubuntu` 所有并兼容 Linux/macOS 的 `stat` 实现，避免 GNU `stat -f` 被误当成 BSD 文件属性查询。

- 修正 native staging 隔离测试图片根目录权限，避免初始化为应用用户所有导致测试资源前置校验拒绝。

- 移除普通 staging/生产代码部署中的无界全库 MySQL dump；部署现在必须 fail-fast 校验 native parallel 配置、旧栈停止状态和可用内存，数据迁移备份与代码发布流程分离。

- 修正 native 数据目录权限：项目文件继续由 `ubuntu` 持有，同时为 MySQL、Redis、Meilisearch 和应用服务组保留必要的读写权限；修正 native Redis/Meilisearch 配置文件的服务组读取权限。

- 修正 staging 部署计时在 GNU `date` 下误把纳秒拼接为毫秒的问题，避免生成虚假的超长部署耗时。

- 修复 native staging 只启动 18081 内部 edge、但公网 Nginx 仍停留在旧 8080 upstream 导致域名超时的问题；安装器现在生成并校验宿主 80/443 公网入口，部署健康后自动启用并 reload `nginx.service`。

- 修复多服务宿主机上共享 `nginx.service` 被错误绑定到单个项目的问题；共享 unit 现在不依赖 bytedepth，native staging 只安装自己的站点配置并在 native edge 健康后 reload 公网入口。

- 补充多服务宿主机约束：staging 默认目标为 129，旧 124 仅保留 Docker；bytedepth 不得替换、重启或停用共享 Nginx，只能校验自己的站点配置并 reload。

- 修正 staging 证书续期流程，改用共享 Nginx 的 webroot ACME challenge，不再为申请证书停止整台机器的 80/443 入口。

- 修正 staging SSH 预检中嵌套单引号导致的本地 shell 截断问题，并增加静态契约检查，避免 URL 被误当成本地命令执行。

- 修正 native staging E2E 契约 fixture 仍使用旧 canonical 服务名和端口的问题，确保测试 fake 与 129 的隔离 native 槽位一致。

- 修正测试槽 manifest 硬编码 8080 导致 native app 端口 18080 被拒绝的问题，manifest 与校验现在使用显式 native app port。

- 修正 E2E fixture 未替换 native `SLOT_ENV` 路径导致本机写入 `/run/bytedepth` 失败的问题。

- 修正 native 测试槽共享图片根目录仍使用 0770 的问题，统一为 ubuntu 所有、0700 根目录，并让异常清理沿用显式 native 图片根路径。

- 修正 staging fixture 校验依赖未安装在 129 上的 `rg`，运行时改用宿主机基础工具，并增加契约检查防止再次引入开发机专用命令。

- 修正 native 测试槽管理员 MySQL 连接未显式指定 13306、回退到 3306 的问题，并统一通过端口 helper 连接隔离数据库。

- 修正 staging 测试槽 teardown 仍使用 MySQL 默认 3306 的问题，确保失败清理也通过 native 端口 helper 删除隔离资源。

- 修正 staging Maven bootstrap 未显式预热 Surefire JUnit Platform provider、导致离线集成测试回退公共镜像失败的问题。

- 修正 Redis 基线快照在 Ubuntu `/tmp` 保护策略下因 root 写入前 chown 为 ubuntu 而失败的问题，临时文件保持 root 所有直到写入完成。

- 固化 SSH 远端命令的引号、反斜杠和 awk `$2` 转义契约，避免多层 shell 解析后出现远端变量展开错误。

## [v2.25.14] - 2026-09-26

**Tag**：`v2.25.14`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：生产 native green 公网 Nginx 整体替换；切流前停止旧 Docker Nginx，停蓝应用后重新执行最终数据导入，再启动 native 公网 Nginx。
**回滚基线**：`v2.25.2`

### Fixed

- 生产公网入口改为独立 native green Nginx systemd 服务；旧 Docker Nginx 配置保持不变，切流失败时停止新入口并启动旧入口和蓝应用回退。
- 修复切流时最终数据导入发生在公网流量停止之前的问题；现在停旧入口、停蓝应用后重新执行 final-sync，确保 green 使用停流后的最新数据。

## [v2.25.13] - 2026-09-25

**Tag**：`v2.25.13`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：修复生产 native green final-sync 清空中间件目录后丢失 Redis/Meilisearch 配置、导致数据同步完成但绿色服务无法启动的问题。
**回滚基线**：`v2.25.2`

### Changed

- 修复发布例外契约测试的环境变量隔离，保证正常 staging evidence 门禁测试不受外层发布例外影响。

- 对仅生产部署迁移脚本的紧急修复，支持项目所有者显式批准跳过远程 staging 集成/E2E；本地发布清单、静态契约和生产 green 切流前检查仍然强制执行。

### Fixed

- 修复生产 native green final-sync 清空 MySQL、Redis、Meilisearch 数据目录后未重新渲染服务配置的问题；清理后会重新安装 native 服务栈，并在切流前验证中间件真正就绪。

## [v2.25.12] - 2026-09-25

**Tag**：`v2.25.12`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：修复 native green MySQL 初始化认证和不完整迁移状态复用问题；失败时保持 Docker blue 提供线上访问。
**回滚基线**：`v2.25.2`

### Fixed

- 修复生产 native green MySQL 初始化后使用 `mysqladmin ping` 误判认证成功、导致数据库导入失败的问题；迁移现在区分服务就绪与 root 凭据校验，兼容空密码 bootstrap 和已有 green 数据目录，并在导入后显式设置蓝环境密码。
- 修复生产 native green 准备阶段失败后仍保留 `prepared` 标记、下一次发布复用不完整数据的问题；只要 green 准备或预检启动过但发布未完成，就保留 `uncertain` 状态并阻止后续自动复用。

## [v2.25.11] - 2026-09-25

**Tag**：`v2.25.11`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：修复 native green final-sync 失败时错误继续切流的问题；失败时保持 Docker blue 提供线上访问。
**回滚基线**：`v2.25.2`

### Fixed

- 修复生产 native green MySQL 初始化后使用 `mysqladmin ping` 误判认证成功、导致数据库导入失败的问题；迁移现在区分服务就绪与 root 凭据校验，兼容空密码 bootstrap 和已有 green 数据目录，并在导入后显式设置蓝环境密码。
- 修复生产 native green 准备阶段失败后仍保留 `prepared` 标记、下一次发布复用不完整数据的问题；只要 green 准备或预检启动过但发布未完成，就保留 `uncertain` 状态并阻止后续自动复用。

- 修复生产红绿发布在 final-sync 失败时因 Bash `errexit` 在 `if ! function` 条件上下文中被抑制、错误继续切流的问题；final-sync 现在直接执行，失败会保留不确定状态、停止 green 并恢复 Docker blue，禁止 native 失败影响线上访问。

## [v2.25.10] - 2026-09-25

**Tag**：`v2.25.10`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：修复 v2.25.9 native green 应用因生产主机缺少 Java 25 而在切流前失败的问题。
**回滚基线**：`v2.25.2`

### Fixed

- 生产 native green 安装器现在会准备并验证 Java 25，并使用目标主机实际解析出的 Java 路径渲染 systemd 应用服务；Java 25 不可用时在 Docker blue 仍提供流量阶段 fail-fast。

## [v2.25.9] - 2026-09-25

**Tag**：`v2.25.9`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：修复 v2.25.8 native green edge 前置检查失败；失败阶段未停止 Docker blue。
**回滚基线**：`v2.25.2`

### Fixed

- 修复生产 native green Nginx 以 `ubuntu` 运行时依赖 `/var/lib/nginx/body` 等默认 root 临时目录的问题；安装器现在创建并使用 green root 下的 body、proxy 等临时目录，native 预检失败仍不会影响 Docker blue。
- 修复 staging 制品上传失败或远程安装中断后残留 `/tmp/bytedepth-staging-<SHA>` 临时目录的问题，避免历史 JAR 制品占满 staging 的 `/tmp` tmpfs。

## [v2.25.8] - 2026-09-25

**Tag**：`v2.25.8`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：重新发布生产 native green 前置依赖修复；v2.25.7 在切换 Docker blue 之前失败，未影响线上 Docker 访问。
**回滚基线**：`v2.25.2`

### Fixed

- 重新发布生产 native green 前置依赖复核修复：即使已有 `prepared` 标记，也会在停止 Docker blue 之前重新校验并补齐宿主依赖，native 失败时保持 Docker blue 可访问。

## [v2.25.7] - 2026-09-25

**Tag**：`v2.25.7`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：待 staging 集成测试、E2E 与生产验收。
**回滚基线**：`v2.25.2`

### Fixed

- 修复生产 Docker 入口宿主机缺少 nginx 二进制导致 native green edge 以 `203/EXEC` 失败的问题；安装 green 前置依赖时自动安装 `nginx-core`，并屏蔽其 package maintainer scripts，避免触碰 Docker 公网入口。
- 修复生产 green 已存在 `prepared` 标记时跳过 native 前置依赖复核的问题；每次部署都会先重新校验并补齐 `nginx` 等宿主依赖，前置失败仍停留在 Docker blue 切流前。

## [v2.25.6] - 2026-09-25

**Tag**：`v2.25.6`（由本次 release:prepare 创建）
**Commit**：由本次 release:prepare 冻结
**部署**：staging 集成测试与 E2E 已通过，待生产验收。
**回滚基线**：`v2.25.2`

### Fixed

- 修复生产 native green Meilisearch 启动后立即健康检查的时序竞态；部署现在在连接被拒绝时继续等待直到服务真正就绪，避免短暂启动窗口被误判为 native 失败。

## [v2.25.5] - 2026-09-25

**Tag**：`v2.25.5`（待 `release:prepare` 创建正式 Tag）
**Commit**：待候选提交冻结后填写
**部署**：待 staging 与生产验收。
**回滚基线**：`v2.25.4`

### Fixed

- 修复生产 native green Redis 使用 `Type=simple` 启动后立即探测端口的时序竞态；部署现在轮询 Redis 鉴权 `PING` 直到真正就绪，避免短暂 `Connection refused` 被误判为 native 失败。

## [v2.25.4] - 2026-09-25

**Tag**：`v2.25.4`（待 `release:prepare` 创建正式 Tag）
**Commit**：待候选提交冻结后填写
**部署**：待 staging 与生产验收。
**回滚基线**：`v2.25.3`

### Fixed

- 修复生产 native green 发布在 Ubuntu 宿主机上的 MySQL 密码健康检查、MySQL 数据目录权限、Redis systemd 就绪类型和 overcommit 前置配置；native 失败时继续保持 Docker blue 可访问。

## [v2.25.3] - 2026-09-25

**Tag**：`v2.25.3`（待 `release:prepare` 创建正式 Tag）
**Commit**：待候选提交冻结后填写
**部署**：待 staging 与生产验收。
**回滚基线**：`v2.25.2`

### Changed

- 将 staging 与生产运行时统一为宿主机原生 systemd 部署，使用不可变 JAR、SHA256 manifest 和原子 `current` 软链接。
- 为 staging 集成测试和 E2E 增加基于 Spring Profile、`run_id` 和资源 manifest 的 MySQL、Redis、Meilisearch 与图片资源隔离及自动清理。
- 保持多服务宿主机共享 Nginx 边界，测试槽只接管 bytedepth 应用，不影响其他项目。

### Fixed

- 修复 native staging 部署、测试槽、edge 恢复、内存保护、文件归属和生产发布校验中的问题，避免测试结束后公网入口失效或资源越界。

### Tests

- staging 集成测试和全量 E2E 将在正式发布前按当前候选 SHA 重新执行并记录 commit-bound evidence。

## [v2.25.2] - 2026-09-24

**Tag**：`v2.25.2`
**Commit**：`b9ffd0b5029c804f7044b52d6ebe32aa11baba0c`
**部署**：2026-09-24 07:27:50 UTC；生产单机（`175.24.197.202`）已部署并验收通过。版本接口、只读页面回归和日志门禁均通过。
**回滚基线**：`v2.25.1`

### Fixed

- 为 `@Async` 提供唯一命名的 `taskExecutor`，消除生产启动时 Spring 无法选择异步执行器的 WARNING。
- 将缺失静态资源按正常 404 处理，避免客户端请求不存在图片时被全局异常处理器记录为 ERROR。

### Tests

- staging 集成测试 12/12 通过；全量 E2E 22 个通过、12 个按既有设备条件跳过、0 个失败。

## [v2.25.1] - 2026-09-24

**Tag**：`v2.25.1`
**Commit**：`6a96c364ce78af2b9d8348240c38124744d63dbf`
**部署**：2026-09-24 05:26:06 UTC；生产部署完成，但发布后日志门禁发现既有异步执行器 WARNING 与缺失静态资源 ERROR，未记为最终验收通过。
**回滚基线**：`v2.25.0`

### Changed

- 文章顶层代码块统一使用可复制、带行号、可展开/收起的代码组件；未标注语言时显示中性的 `Code`，不杜撰文件名。
- 显式 `tabs:` 代码继续使用多语言 Tab；每个面板独立维护语法高亮、行号、复制和展开/收起状态，显式 `fold` 才默认收起。
- 代码块组件兼容 Obsidian Codeblock Customizer 的 `group`/`tab` 元数据，支持 `:` 与 `=` 参数形式及省略 `tab` 时按语言名回退；同步前校验同组代码块连续性和重复有效页签。

## [v2.25.0] - 2026-09-23

**Tag**：`v2.25.0`
**Commit**：`7222c38ec962ff1dce1e55621c44baa697a46b6b`
**部署**：2026-09-23 02:56:42 UTC；生产单机（`175.24.197.202`）已部署并验收通过。完整 Compose 服务正常，生产版本接口、SNI 查询和只读查询回归均通过。
**回滚基线**：`v2.24.3`

### Changed

- 文章顶层代码块统一为可复制、带行号、可展开/收起的组件；普通代码块和未标注语言代码块保持兼容，不杜撰文件名。
- 支持显式 `tabs:` 多语言代码 Tab；每个代码面板独立维护语法高亮、行号、复制和展开/收起状态，显式 `fold` 才默认收起。

### Tests

- staging 集成测试 12/12 通过；全量 E2E 22 个通过、12 个按既有设备条件跳过、0 个失败。

## [v2.24.3] - 2026-09-22

**Tag**：`v2.24.3`
**Commit**：`e1e6a6452c3a966d38126dd21ed05cd7c90c528f`
**部署**：2026-09-22 15:44:17 UTC；生产单机（`175.24.197.202`）已部署并验收通过。完整 Compose 服务正常，生产 SNI 查询回归通过。
**回滚基线**：`v2.24.2`

### Fixed

- 修复访问统计“全部”时间范围误显示上一周期对比曲线的问题；今天、本周、本月和本年保留同比，“全部”从配置的本站上线日（2026-06-01）开始。

## [v2.24.2] - 2026-09-22

**Tag**：`v2.24.2`
**Commit**：`29f459c`（候选提交；待 release:prepare 生成正式 Tag 提交）
**部署**：待 staging 与生产验收。
**回滚基线**：`v2.24.1`

### Changed

- 补充 staging E2E 凭据通过 SSH 安全注入的执行方式，并增加对应契约检查。
- 专栏文章侧边栏改用完整页面导航，禁止通过局部替换整篇文章绕过页面脚本初始化。

### Fixed

- 修复双击选择段落后创建划线时，元素节点边界被错误计算为全文偏移，导致后续正文被一并划线的问题。
- 修复访问统计和文章正文依赖外部图表 CDN 导致资源加载失败、国家流量图不渲染或 Mermaid 页面报错的问题，改为使用项目内固定版本资源；Mermaid 延后初始化，避免阻塞文章批注脚本。
- 修复访问统计“国家 / 地区流量分布”因原始访问日志与归档国家统计表排序规则不一致而接口 500、图表不显示的问题。

### Tests

- 新增专栏侧边栏完整文档导航回归测试，验证文章页面重新加载并完成正文初始化。

## [v2.24.1] - 2026-09-22

**Tag**：`v2.24.1`
**Commit**：`7d53deb48ddb763a22030b8c5f52ce02770bb1c6`
**部署**：2026-09-22 09:34:25 UTC；生产单机（`175.24.197.202`）已部署并验收通过。完整 Compose 服务正常，启动窗口内的瞬时 502 经重试后恢复，生产验证通过。
**回滚基线**：`v2.24.0`

### Fixed

- 修复双击选择段落后创建划线时，元素节点边界被错误计算为全文偏移，导致后续正文被一并划线的问题。

## [v2.24.0] - 2026-09-22

**Tag**：`v2.24.0`
**Commit**：`565ce058dd61d4ae977fa495c7f2c2a28645787a`
**部署**：2026-09-22 06:52:23 UTC；生产单机（`175.24.197.202`）已部署并验收通过。完整 Compose 服务正常，启动窗口内的瞬时 502 经重试后恢复，生产验证通过。
**回滚基线**：`v2.23.0`

### Fixed

- 修复文章批注在正文新增、修改、删除后锚点不更新或失效划线仍显示的问题。
- 修复访问统计和文章正文依赖外部图表 CDN 导致资源加载失败、国家流量图不渲染或 Mermaid 页面报错的问题，改为使用项目内固定版本资源；Mermaid 延后初始化，避免阻塞文章批注脚本。
- 修复访问统计“国家 / 地区流量分布”因原始访问日志与归档国家统计表排序规则不一致而接口 500、图表不显示的问题。

### Tests

- 新增批注正文更新的 MySQL 集成测试与 staging 管理账号 E2E，覆盖段落插入、存活评注重定位及划线文字删除后的隐藏。
- 完成 staging 集成测试 12/12 与全量 E2E 30 个用例验证（19 通过、11 按设备/场景跳过）。

## [v2.23.0] - 2026-09-21

**Tag**：`v2.23.0`
**Commit**：`effdd9ce83b0d8569fbfe23b9f3c4eecc4d5cfbf`
**部署**：2026-09-21 12:01:16 UTC；生产单机（`175.24.197.202`）已部署并验收通过。完整 Compose 服务正常，SNI 首页、查询、文章、专栏、搜索、项目及实际文章图片均返回 200。
**回滚基线**：`v2.22.0`

### Fixed

- 修复文章详情页专栏侧边栏名称因复用正文链接颜色而在深色背景上不可见的问题。

### Changed

- 发布门禁允许技术债文档中明确登记的精确 Maven WARNING，其余未登记的 WARNING/WARN 继续阻断 staging 和生产发布。

## [v2.22.0] - 2026-09-21

**Tag**：`v2.22.0`
**Commit**：`3c475cfa48712442785178cf73a340e8a687502e`
**部署**：待生产验收。
**回滚基线**：`v2.21.0`

### Changed

- 专栏文章详情页在文章开头增加紧凑的上一篇、下一篇导航，继续按专栏目录顺序跳转；保留左侧专栏目录和底部完整导航。

### Fixed

- 修复文章 Markdown 更新后阅读批注使用原始 Markdown 偏移导致的划线/评注错位；重算改用渲染后的阅读文本，并对被删除或无法确认锚点的批注执行逻辑隐藏。

### Tests

- 新增批注内容更新的 MySQL 集成测试与 staging 管理账号 E2E，覆盖段落插入、存活评注重定位及划线文字删除后的隐藏。

## [v2.21.0] - 2026-09-21

**Tag**：`v2.21.0`
**Commit**：`091f1595879d5182cc5b097d6f52ef66910badb5`
**部署**：2026-09-21 07:53:25 UTC；生产单机（`175.24.197.202`）已部署并验收通过。完整 Compose 服务正常，SNI 首页、查询、文章、专栏、搜索、项目及实际文章图片均返回 200。
**回滚基线**：`v2.20.0`

### Changed

- 文章详情页专栏导航改为按专栏顺序阅读，文章开头支持查看并跳转专栏内任意文章；桌面端上一篇/下一篇改为紧凑布局，移动端保留触控空间。
- 文章详情页与专栏文章选择器显示预计阅读时长，按正文可见字符数以每分钟 500 字向上取整，最少显示 1 分钟。
- 文章详情页恢复 PC 与移动端左侧吸附式专栏导航，增加文章顶部显式触发按钮；专栏进度统一使用金橙到珊瑚渐变、当前位置标记和百分比文案。
- 前台专栏列表按 MySQL 中文排序规则排列；首页及公开文章列表的“最新”改按最后修改时间倒序，并以文章 ID 作为稳定兜底。

## [v2.20.0] - 2026-09-21

**Tag**：`v2.20.0`
**Commit**：`41c7ba7e4e652dcf8e5fffc5462c757707ae4734`
**部署**：2026-09-21 00:10:32 UTC；生产单机（`175.24.197.202`）已部署并验收通过。
**回滚基线**：`v2.19.0`

### Added

- 专栏文章详情页展示专栏进度、预计阅读时长，并支持从文章开头跳转专栏内任意文章。
- 专栏侧边栏支持按专栏顺序浏览文章，并提供上一篇、下一篇导航。

### Changed

- 专栏导航在桌面端采用紧凑布局，在移动端保留触控空间；进度条使用金橙到珊瑚渐变并标记当前位置。

### Fixed

- 修复批注选择弹层在窄视口下可能超出可视区域的问题。

## [v2.19.0] - 2026-09-20

**Tag**：`v2.19.0`
**Commit**：`8e153592279d0b49da6b2df069a1d16c9f4de175`
**部署**：2026-09-20 15:31:10 UTC；生产单机（`175.24.197.202`）已部署并验收通过。
**回滚基线**：`v2.18.1`

### Changed

- 访问明细仅保留最近 7 天；超过 7 天的文章与页面访问日志按小时归档为 PV，并按自然日保留国家分布统计。
- 新增 V25 访问统计聚合、归档状态和表空间维护状态表；应用内 Spring 定时任务负责归档与低峰表空间整理，不需要宿主机新增 cron。

### Fixed

- 修复跨多个小时归档同一天访问数据时，国家日聚合主键重复导致归档定时任务持续失败的问题。
- 修复后台文章访问明细查询注解中的比较运算符编码错误，恢复访问明细分页与总数查询。

### Compatibility

- V25 为向后兼容的追加迁移；回滚应用版本时不得删除 V25 表，旧版本仍可继续写入访问明细，恢复新版本后可继续归档。
- 统计查询同时兼容历史聚合数据与最近 7 天明细；本次不改变访问统计 API 的时间范围语义。

## [v2.18.1] - 2026-09-20

**Tag**：`v2.18.1`
**Commit**：`0c71d7d765ee86816604eec60e557702e8141bed`
**部署**：2026-09-20 11:27:54 UTC；生产单机（`175.24.197.202`）已部署并验收通过。
**回滚基线**：`v2.18.0`

### Changed

- 版本记录页将 `Unreleased` 置顶，并按 SemVer 版本号倒序展示正式版本。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.18.0] - 2026-09-20

**Tag**：`v2.18.0`
**Commit**：`7b105ce075177a5e6eb847e27e3b696a9cdaf57f`
**部署**：2026-09-20 06:46:22 UTC；生产单机（`175.24.197.202`）已部署并验收通过。
**回滚基线**：`v2.17.0`

### Changed

- staging 使用深琥珀填充与金色描边的独立 favicon、PWA 图标和 manifest，与 production 标签页保持同一 `B` 标识但可直接区分环境。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.17.0] - 2026-09-20

**Tag**：`v2.17.0`
**Commit**：`c9835e923e39837512ee5dc1a0888aec21dbe937`
**部署**：2026-09-20 04:07:56 UTC；生产单机（`175.24.197.202`）已部署并验收通过。
**回滚基线**：`v2.16.0`

### Added

- 文章公开详情页展示内容版本号；标题或正文实际变更时自动递增。

### Compatibility

- 新增 Flyway V24 `post.content_version` 字段；现有文章按创建时间与最后更新时间初始化为 `v1` 或 `v2`，不保存历史正文。

## [v2.16.0] - 2026-09-19

**Tag**：`v2.16.0`
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待生产验收。
**回滚基线**：`v2.15.10`

### Added

- 后台评论管理支持通过二次确认永久删除评论。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.15.10] - 2026-09-17

**Tag**：`v2.15.10`
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待生产验收。
**回滚基线**：`v2.15.9`

### Fixed

- 优化文章图片灯箱的固定舞台、放大拖拽抓手与平移边界，修复窄高比图片放大后查看不完整的问题。
- 修复专栏文章侧边栏的独立滚动，鼠标或触摸在侧栏内操作时不再带动正文滚动。

### Added

- 生产验收对完整 compose 重建后的应用启动窗口使用带延迟的 HTTPS 重试，避免瞬时 502 误判发布失败。

## [v2.15.9] - 2026-09-17

**Tag**：`v2.15.9`
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待生产验收。
**回滚基线**：`v2.15.8`

### Changed

- 统一本机生产部署入口为远程编排脚本，避免误执行生产主机内部脚本。
- staging 切换为 `https://staging-bytedepth.bytedepth.cn/` 独立入口；按 `BYTEDEPTH_ENVIRONMENT` 隐藏 staging 的 RSS/sitemap/自动发现，并保留生产环境公开入口。
- staging 证书签发后由 124 同步到 175 的生产边缘；175 只提供 TLS 握手并拒绝内容请求，避免证书监控命中共享站点证书。
- 旧域名 `staging.bytedepth.cn` 在 175 补齐独立证书并恢复上一版生产入口跳转，避免旧入口证书告警。
- 证书签发、续期、同步和生产发布入口补充有效期/密钥匹配/权限/known_hosts 的 fail-closed 校验。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.15.8] - 2026-09-16

**Tag**：`v2.15.8`
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待 staging 验收。
**回滚基线**：`v2.15.7`

### Fixed

- 修复首页 slogan 脚本解析错误导致文案不显示的问题。
- 访问统计选择单日范围时改为按小时展示趋势。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.15.7] - 2026-09-15

**Tag**：`v2.15.7`
**Commit**：`62e69858e3cb0ab01057a591ca09c72309ccd5fd`
**部署**：生产已于 2026-09-15 部署并验收通过。
**回滚基线**：`v2.15.6`

### Changed

- 访问统计快捷时间统一转换为显式日期范围，并将自定义范围选择改为联动的日历弹层。

### Fixed

- “今天”统计范围覆盖当天 00:00:00 至 23:59:59，不再截止到当前时刻。

## [v2.15.6] - 2026-09-15

**Tag**：由受控 Maven Release 流程创建。
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待验收。
**回滚基线**：`v2.15.5`

### Added

- 重构后台访问统计的周、月、年自然周期展示，补充自定义日期范围选择，并支持按日、月、小时下钻。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.15.5] - 2026-09-14

**Tag**：由受控 Maven Release 流程创建。
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待发布。
**回滚基线**：`v2.15.4`

### Fixed

- 生产 Compose 声明共享 Maven 构建上下文，避免将 `maven-cache` 误解析为镜像。

## [v2.15.4] - 2026-09-14

**Tag**：由受控 Maven Release 流程创建。
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待发布。
**回滚基线**：`v2.15.3`

### Fixed

- 增加 `/version` 构建元数据端点，统一 staging 与生产版本核验。
- staging Docker 构建统一复用共享 Maven 仓库并支持离线构建。

### Compatibility

- 无数据库迁移或业务 API 语义变更。

## [v2.15.3] - 2026-09-14

**Tag**：由受控 Maven Release 流程创建。
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待发布。
**回滚基线**：`v2.15.2`

### Fixed

- 生产发布验收查询应用日志时使用 compose 中唯一的 `bytedepth-app` 服务名，避免通用 `app` 名称导致日志检查静默失败；脚本契约测试覆盖该约束。

### Compatibility

- 无数据库迁移、API 或业务行为变更。

## [v2.15.2] - 2026-09-14

**Tag**：由受控 Maven Release 流程创建。
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待发布。
**回滚基线**：`v2.15.1`

### Fixed

- 生产发布验收从文章列表动态取得文章路径后直接请求该路径，不再错误附加不存在的 `/blog` 前缀；静态契约测试防止该错误回归。

### Compatibility

- 无数据库迁移、API 或业务行为变更。

## [v2.15.1] - 2026-09-14

**Tag**：由受控 Maven Release 流程创建。
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待发布。
**回滚基线**：`v2.15.0`

### Changed

- 统一 ByteDepth、Career 与 Toolbox 的 Java 25 Maven Wrapper、staging 运行时预热、共享 Maven 仓库与共享 Chromium 使用方式。
- 发布流程新增 Linux 脚本契约门禁、commit-bound staging integration/E2E evidence 和阶段耗时记录，避免跨平台脚本问题延迟到完整质量门禁后才暴露。

### Compatibility

- 无数据库迁移或 API 破坏性变更。

## [v2.15.0] - 2026-09-10

**Tag**：`v2.15.0`
**Commit**：发布提交由受控 Maven Release 流程创建。
**部署**：待验收。
**回滚基线**：`v2.14.0`

### Added

- 新增公开“网络地图”页面，以版本控制的 YAML 目录展示 ByteDepth 子站与常用官方技术站点；新增站点或分组无需数据库变更。
- 全站导航增加网络地图入口；staging 明示正式站 `bytedepth.cn` 链接。

### Changed

- 网络地图的全部外链均在新标签页安全打开，并以可访问的外链提示图标标识。

### Compatibility

- 无数据库迁移或 API 破坏性变更；可回滚至 `v2.14.0`。

## [v2.14.0] - 2026-09-10

**Tag**：`v2.14.0`
**Commit**：`13b33b0b80540194bc1a70deb1f4e740c6059957`
**部署**：2026-09-10 10:14 CST；生产单机（175.24.197.202）已部署并验收。完整 Compose 服务正常（MySQL、Redis、MeiliSearch healthy；app、nginx、file-server Up）；发现流首页与翻页、最新、热门、文章、专栏、搜索、项目及 RSS 均返回 200，应用日志无 WARNING/ERROR。
**回滚基线**：`v2.13.0`

### Added

- 首页默认改为确定性的“发现”信息流：以热门文章为主，首屏每四篇穿插最多两篇新发布文章，并以“新发布”标签标识。

### Changed

- 发现流在所有热门分页中排除首屏新文章候选，后续页面不重复插入；`最新` 与 `热门` 保持纯时间、纯热度排序。

### Compatibility

- 无数据库迁移或 API 破坏性变更。

## [v2.13.0] - 2026-09-08

**Tag**：`v2.13.0`
**Commit**：`40a7dcd231da5c11bdeee2c00e2d03397aaffcd2`
**部署**：2026-09-08 20:42 CST；生产单机（175.24.197.202）已部署并验收。完整 Compose 服务正常（MySQL、Redis、MeiliSearch healthy；app、nginx、file-server Up）；SNI 首页、RSS、项目页与搜索均返回 200，`/feed.xml` 返回标准 `application/rss+xml;charset=UTF-8`，首页含 RSS 自动发现标记与顶部订阅图标，应用日志无 WARNING/ERROR。
**回滚基线**：`v2.12.0`

### Added

- 公共顶部导航增加可访问的标准 RSS 图标链接；页面 head 增加 RSS 自动发现标记，订阅地址为 `/feed.xml`。
- RSS 2.0 按文章最近发布或更新时间排序，已发布的存量文章与后续 Obsidian 导入、同步更新自动进入订阅源，无额外同步步骤。
- 建立版本化 ADR 机制，并记录 RSS 发布状态的决策。

### Changed

- E2E 批注测试从 staging 中实际存在的文章正文动态读取被选文本，不再依赖已移除的固定种子文章。
- 明确 staging 是唯一的 E2E、集成、部署验收与项目所有者验收环境；本机环境缺失不得阻塞 staging 验证。

### Compatibility

- 无数据库迁移或破坏性 API 变更；可回滚至 `v2.12.0`。

## [v2.12.0] - 2026-09-06

**Tag**：`v2.12.0`
**Commit**：`b3f58afb5272b804e68d38590d22e06944e72f02`
**部署**：2026-09-06 22:49 CST；生产单机（175.24.197.202）已部署。完整 Compose 服务正常（MySQL、Redis、MeiliSearch healthy；app、nginx、file-server Up）；SNI 首页、最新/翻页/热门、文章、旧链接 302→200、专栏、搜索、项目及实际文章图片均返回 200，应用日志无 WARNING/ERROR。
**回滚基线**：`v2.11.12`

### Added

- 移动端浏览器原生选中文本后保留“划线”入口：点击后仅显示颜色选择，避免与浏览器的复制等系统菜单重复；桌面端完整的复制、划线和评论菜单保持不变。

### Fixed

- staging 数据同步使用正确的 `bytedepth-app` 服务名，并将 MySQL、Redis 密码通过容器环境变量传递；MeiliSearch 快照导入使用可控的临时容器，防止同步长时间残留。
- staging 缺失的图片副本已恢复，真实文章页的桌面与移动端划线 E2E 覆盖跨文本节点的划线场景。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置格式变更；可回滚至 `v2.11.12`。

## [v2.11.12] - 2026-08-26

**Tag**：`v2.11.12`
**Commit**: b6706feb10f14a1d7a587c93320c0702e4ccb0d4
**部署**: 2026-08-26 21:08 CST；生产单机（175.24.197.202）已部署。`upload-ip` 放宽至 60次/分钟生效：连续 25 次上传 0 个 429（旧 20/h 第 21 次起 429）；首页 HTTPS 200；带文件上传 200 返回 `/images/...`；五容器 Up/Healthy，部署零 ERROR。
**回滚基线**：`v2.11.11`

### Changed

- 图片上传限流 `upload-ip` 从 20次/小时 放宽至 60次/分钟（桶容量 60、每秒补 1 令牌）：单管理员场景下 Obsidian 同步脚本批量上传令牌耗尽后被 429 卡住且恢复极慢，放宽后批量上传基本无感。

## [v2.11.11] - 2026-08-26

**Tag**：`v2.11.11`
**Commit**: a3020e8d5b5a4b89639c25aadc16a5586c48f1c8
**部署**: 2026-08-26 14:40 CST；生产单机（175.24.197.202）已部署。序号修复生产生效（文章左侧面板 1-6、专栏详情 1-9，均从 1 起）；首页/文章列表/详情/专栏列表/详情/搜索/项目 SNI 回归 200；部署零 ERROR。
**回滚基线**：`v2.11.10`

### Fixed

- 专栏文章序号显示修复：序号此前直接取 `post.series_order` 字段原值，文章移出专栏后该字段未重排产生空洞（如 4-9），导致文章详情页左侧专栏面板与专栏详情页序号从 4 开始而非 1。序号改用列表循环位置，与 `series_order` 字段解耦：文章详情页左侧面板（全量）用 `iterStat.count`；专栏详情页（分页）用 `(currentPage-1)*pageSize+postStat.count` 保证跨页连续；后台专栏列表（全量）用 `iter.count`。补 WebMvcTest 覆盖位置序号与跨页全局位置。
- 工程陷阱补充 SSH 断开后远程命令存活规则：同步 `ssh "cmd"` 断开会 SIGHUP 远程前台进程，长任务需 `nohup`/`setsid` 脱离会话并重定向日志再轮询。

## [v2.11.10] - 2026-08-25

**Tag**：`v2.11.10`
**Commit**: d90fd1f4bb41fb968e11632d6d6df4f88bd4f7e9
**部署**: 2026-08-25 11:36 CST；生产单机(175.24.197.202)已部署。nginx conf.d 宿主挂载生效,career 路由 nginx 重建后不丢;certbot deploy hook 已安装。career.bytedepth.cn 证书正确、HTTP 302;bytedepth.cn HTTP 200、连续 3 次无 career 间歇;部署零 ERROR。
**回滚基线**：`v2.11.9`

### Fixed

- nginx conf.d 持久化挂载：`nginx.conf` 加 `include /etc/nginx/conf.d/*.conf`，compose nginx 挂载宿主 `/opt/nginx-conf.d`，解决同 IP 多站点（career）路由在 nginx 容器重建后丢失导致证书域名不匹配的问题。新增域名的 conf 写入 `/opt/nginx-conf.d/` 自动加载、部署不丢。
- certbot 续期 deploy hook：`/etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh` 续期后自动 reload nginx，所有证书续期生效无需手动操作。
- `deploy/README.md` 增补同 IP 多站点部署约束（service 名带工程前缀、conf.d 注入规则、禁止 docker cp 到容器）。

## [v2.11.9] - 2026-08-25

**Tag**：`v2.11.9`
**Commit**: 26b4fdabaa4b4ea773b2f94f5f98f0ac50bee1e8
**部署**: 2026-08-25 11:09 CST；生产单机(175.24.197.202)已部署。nginx service 名 bytedepth-app 生效,--remove-orphans 清旧容器,部署零 ERROR。首页 HTTPS 200、连续 6 次稳定返回 bytedepth(无 career 间歇)。
**回滚基线**：`v2.11.8`

### Fixed

- 修复 bytedepth.cn 间歇性返回 career 页面：bytedepth 与 career 共用 Docker 网络，两工程 app service 都叫 `app` 导致 nginx 轮询解析。app service 改名 `bytedepth-app`，nginx upstream 用唯一 service 名；bootstrap 加 `--remove-orphans` 清理旧容器。
- Maven 镜像 `mirrorOf` 从 `central` 改为 `*`，覆盖所有仓库（含 Spring），加速服务器端 Docker 构建。
- 2C2G staging 内存限制：app `-Xmx256m`、Redis `maxmemory 64mb`、Dockerfile Maven `-Xmx512m`，避免构建期间内存耗尽导致 SSH 失联。只 staging 生效，生产不受限。

## [v2.11.8] - 2026-08-24

**Tag**：`v2.11.8`
**Commit**：`41aac46fdab5ccf066695134ea85f6d9a280fee4`
**部署**：2026-08-24 11:45 CST；生产单机（`175.24.197.202`）已部署。MySQL start_period 生效，部署零 ERROR（对比 v2.11.7 的启动时序 unhealthy）。首页 HTTPS 200、灯箱脚本含缩放与平移逻辑、图片 HTTPS 200。
**回滚基线**：`v2.11.7`

### Fixed

- MySQL healthcheck 加 `start_period: 60s`：MySQL 8.0 冷启动（InnoDB 初始化 + TLS 配置约 48 秒）期间不计入 retries，避免部署时 app 依赖因 healthcheck 偶发 unhealthy 启动失败。

## [v2.11.7] - 2026-08-24

**Tag**：`v2.11.7`
**Commit**：`462dadcc8da4f9befb5276e7b25923d73e6387db`
**部署**：2026-08-24 11:35–11:37 CST；生产单机（`175.24.197.202`）已部署。MySQL 冷启动期 healthcheck 偶发 unhealthy（启动时序，最终 healthy），app 依赖等待后正常启动。首页 HTTPS 200、灯箱脚本含缩放逻辑、图片 HTTPS 200。
**回滚基线**：`v2.11.6`

### Fixed

- 图片灯箱接管手机双指、Mac 触控板与 Safari gesture 缩放，只缩放预览图片并阻止底层页面跟随缩放；普通滚轮与单指平移保持原行为，缩放限制为 1–4 倍且切换图片时自动重置。
- 图片灯箱尺寸：宽度 `calc(100vw - 48px)` 撑满视窗（留 24px 边距不贴边）`max-height: calc(100dvh - 48px)` 不超出视窗；`overflow: hidden` 裁剪放大溢出在灯箱内，backdrop 始终覆盖视口，溢出部分有深色底色不露底层页面。
- 图片灯箱放大后（scale > 1）支持灯箱内拖动平移查看溢出部分：Pointer Events 统一鼠标与单指拖动，双指缩放仍由 Touch/Gesture 事件处理；关闭重开平移重置。
- staging 部署的 `bootstrap-ops-deploy.sh` 无条件安装部署 Socket（不再按 mode 跳过）：Socket 是远程触发部署的通道，staging 作为测试环境同样安装以验证该通道；`deploy-staging.sh` 仍校验 `BYTEDEPTH_DEPLOY_MODE=staging` 作为护栏，防止误在生产机运行。
- staging 部署脚本测试在非容器环境（宿主）直接执行时拒绝运行，避免覆盖宿主真实 `/etc/bytedepth-deploy.conf`。
- MySQL healthcheck 改用 `MYSQL_PWD=$MYSQL_ROOT_PASSWORD mysqladmin ping --silent`，消除不带密码导致的 `Access denied` 告警（密码走环境变量，不触发命令行密码 insecure 告警）。

### Changed

- 前端单元测试迁移到 Node 22、Vitest 与 Happy DOM，默认 `npm test` 强制执行灯箱脚本行、分支、函数和语句 100% 覆盖门禁；移除误提交的本机绝对路径 `node_modules` 符号链接并清理弃用依赖告警。
- 明确界面交互、视觉和布局改动统一在 staging 由项目所有者验收，验收通过前不得创建生产版本或部署生产。
- staging 验收提前到 PR 合并 `main` 之前：`deploy-staging.sh` 接受 origin 上任意命名分支（默认 `main`）用于预发验收，验收通过后才合并 `main`。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置格式变更；包含纯前端 CSS/JS、测试工具链、流程文档及 staging 部署隔离修复。

## [v2.11.6] - 2026-08-22

**Tag**：`v2.11.6`
**Commit**：`d74a8a5909de850acecb3a4f14847f9a4891a098`
**部署**：2026-08-22 14:15–14:25 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.11.5`

### Fixed

- 评注框定位：原 `position:fixed` + JS `requestAnimationFrame` 逐帧 `translate3d` 跟随文字，滚动慢一帧、手机端惯性滚动漂移明显（“框飘字稳”）。改为 `position:absolute` 锚正文文字容器，位置用文档坐标一次算定，滚动时随容器整体带走，0 逐帧漂移。删除 `onScroll` 中 outline 逐帧跟随，仅 load/resize/renderMarks/侧栏开闭/字体加载时重算。`comment-trigger` `top:0→-1px` 修正 active 态边框对齐。`layoutFeed` 卡片在划线滚出视口上方时设 `hidden`。
- 项目规范增补「不带病上线」原则：发布前所有测试必须全绿，既有失败同样不构成放行理由。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；纯前端 CSS/JS 修复；可回滚至 `v2.11.5`。

### Deployment Acceptance

- 两节点部署记录的 Tag 与完整 SHA 完全一致（`d74a8a5`）；数据节点完整 Compose 服务（MySQL/Redis/MeiliSearch healthy、app、nginx、file-server）与应用节点 Compose 服务（app、nginx）均正常。
- 两节点应用均成功连接 MySQL 并经 Flyway 验证 schema；本次为纯前端 CSS/JS 修复，无数据库迁移。
- 两节点分别经 IP 与 SNI HTTPS（`https://bytedepth.cn`）验证首页、文章列表与实际文章详情均返回 `200`。

## [v2.11.5] - 2026-08-22

**Tag**：`v2.11.5`
**Commit**：`7be3edb4d22238a8d24f64f8e217cbd2cf7bf357`
**部署**：2026-08-22 11:33–11:38 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.11.4`

### Fixed

- 修复 session 过期（默认 60 分钟）后 CSRF token 随旧 session 失效、页面加载时一次性读取的 token 过期，导致 POST `/annotations` 被后端 CSRF 过滤器拦截返回 403、前端兜底成「划线失败，请重试」的问题。前端现对 403 自动刷新 token（GET 当前页用 DOMParser 取最新 `meta[name="_csrf"]`，带 `X-CSRF-Refresh` 头并 `cache: no-store`）并重试一次；非 403 不重试。Service Worker 放行带 `X-CSRF-Refresh` 头的请求直达网络，避免 cache-first 返回带旧 token 的缓存 HTML。失败时把 HTTP 状态码挂到失败元素的 `data-status` 属性以便诊断，用户可见文案不变。该修复同时覆盖写评注与删除划线。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；可回滚至 `v2.11.4`。

### Deployment Acceptance

- 两节点部署记录的 Tag 与完整 SHA 完全一致（`7be3edb`）；数据节点完整 Compose 服务（MySQL/Redis/MeiliSearch healthy、app、nginx、file-server）与应用节点 Compose 服务（app、nginx）均正常，应用节点 NFS 图片挂载就绪。
- 两节点应用均成功连接 MySQL 并经 Flyway 验证 schema，无 Flyway、MySQL、Redis 或 MeiliSearch 连接错误；本次为纯前端修复，无数据库迁移。
- 两节点分别经 SNI HTTPS 验证首页最新/翻页/热门、文章列表与详情、旧 ID 跳转、专栏、搜索、项目及实际文章图片均返回 `200`；实际域名的同名回归同样全部返回 `200`。

## [v2.11.4] - 2026-08-22

**Tag**：`v2.11.4`
**Commit**：`7103025f47085cf9a6ae8637a781bbcf0a725d15`
**部署**：2026-08-22 08:01–08:03 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.11.3`

### Fixed

- 修复新建或编辑阅读评注后，接口返回的高精度 ISO 时间直接挤压卡片页脚的问题；列表、创建和更新响应现统一使用 `yyyy-MM-dd HH:mm`，与首屏评注时间保持一致。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；可回滚至 `v2.11.3`。

### Deployment Acceptance

- 两节点部署记录的 Tag 与完整 SHA 一致；数据节点完整 Compose 服务、应用节点 Compose 服务与 NFS 图片挂载均正常。
- 两节点应用均成功连接 MySQL，Flyway 验证 23 个迁移且 schema 保持 v23；数据节点已加载 GeoIP 数据库，应用节点按既有可选能力配置降级为未启用 GeoIP。
- 两节点分别经 SNI HTTPS 验证首页最新/翻页/热门、文章列表与详情、旧 ID 跳转、专栏、搜索、项目及实际文章图片均返回 `200`；实际域名的首页、文章详情和图片回归同样返回 `200`。

## [v2.11.3] - 2026-08-21

**Tag**：`v2.11.3`
**Commit**：`d565a6156dc395517888d78fcb7e742cd1e424b7`
**部署**：2026-08-21 11:39 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.11.2`

### Fixed

- 阅读评注的 PC 跟随卡片、正文划线框与移动端批注统一为帧级位置更新，复用已创建的划线框节点，并避免滚动时修改侧栏占位高度导致的布局反馈；滚动时不再出现抖动或弹簧式尺寸变化。
- 灯箱预览中的 SVG 使用白色画布承托透明区域，文章内原图和其他格式图片保持不变。

### Changed

- 明确关键代码注释规范：维护性注释说明非直观原因、约束和取舍，而非重复代码本身。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；可回滚至 `v2.11.2`。

## [v2.11.2] - 2026-08-21

**Tag**：`v2.11.2`
**Commit**：`1307cf176722192277ce1b2d2dcd53602a93b795`
**部署**：2026-08-21 11:17 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.11.1`

### Added

- 文章正文图片支持独立、可关闭且支持键盘操作的灯箱预览；该能力只作用于正文图片，不影响其他页面组件。

### Fixed

- 移动端阅读批注会随滚动与窗口尺寸重新锚定到划线位置，划线离开视口时自动收起，滚回时恢复；主动关闭后不会因滚动再次弹出。
- 移动端批注移除冗余标题，仅保留由服务端安全生成的 Markdown 正文。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；可回滚至 `v2.11.1`。

## [v2.11.1] - 2026-08-20

**Tag**：`v2.11.1`
**Commit**：`c8e83fc59d31719951c81179de8a32154e93955f`
**部署**：2026-08-20 19:29 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.11.0`

### Fixed

- 修复阅读评注侧栏的裁切边界：评论列表改由纵向布局紧接标题区，跟随评论在「划线评论」分隔线处精确消失，不再受独立固定顶部偏移影响；同时收紧标题与分隔线之间的留白。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；可回滚至 `v2.11.0`。

## [v2.11.0] - 2026-08-20

**Tag**：`v2.11.0`
**Commit**：`97a17b013fb0c7febf7318f1ef7c77fe6e9c3e20`
**部署**：2026-08-20 19:00 CST；数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**回滚基线**：`v2.10.0`

### Fixed

- 修复文章列表的数据库分页：显式启用 MyBatis-Plus MySQL 分页拦截器，`page` 与 `size` 参数重新生成正确的分页查询，不再在任意页返回全部文章。
- 修复阅读评注跟随模式的离屏表现：评注在「划线评论」分隔线处裁切，与正文在导航栏下沿的消失方式一致，不再以低透明度残留。

### Added

- 阅读评注正文支持安全的 Markdown 渲染；服务端使用 CommonMark 与 HTML Sanitizer 生成展示内容，同时保留原始 Markdown 供原地编辑。

### Compatibility

- 无数据库迁移、API 破坏性变更或部署配置变更；可回滚至 `v2.10.0`。

## [v2.10.0] - 2026-08-20

**Tag**：`v2.10.0`
**Commit**：`5f74fd811a452f44dc3c1e2f104972eccd19d516`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-20T10:02:24Z`；应用节点 `2026-08-20T10:04:59Z`
**验收**：两节点部署记录的 Tag 与完整 SHA 一致；数据节点完整 Compose 服务、应用节点 Compose 服务与 NFS 图片挂载均正常。两节点应用均成功连接 MySQL、Redis、MeiliSearch，Flyway 验证 23 个迁移且 schema 保持 v23。两节点分别经 SNI HTTPS 验证首页最新/翻页/热门、文章列表与详情、旧 ID 跳转、专栏、搜索、项目及实际图片均返回预期状态（`200`，旧 ID 首次为 `302` 后跟随为 `200`）；实际域名文章回归为 `200`。两节点公开的 `annotation.js` 均已确认包含原地编辑入口 `openInlineComposer` 与挂载逻辑 `mountInlineComposer`。
**回滚基线**：`v2.9.0`

### Fixed

- 编辑已有阅读评注时，紧凑编辑器在被点击评注卡片的原位置展开，不再跳转为侧栏底部的独立编辑卡片；取消或保存后均恢复原位置卡片。

### Changed

- 建立面向开发者与编程 Agent 的前端设计语言基线，知识库入口要求在改动页面、组件、视觉或交互前先阅读；明确阅读优先、语义色彩、书籍式批注、稳定动效与组件隔离规则。

### Compatibility

- 无数据库迁移、API 或部署配置变更；可回滚至 `v2.9.0`。

## [v2.9.0] - 2026-08-20

**Tag**：`v2.9.0`
**Commit**：`5e3d47ed819becf7d430801ded53e79556f5edce`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-20T09:41:02Z`；应用节点 `2026-08-20T09:43:19Z`
**验收**：两节点部署记录的 Tag 与完整 SHA 一致；数据节点完整 Compose 服务、应用节点 Compose 服务与 NFS 图片挂载均正常。两节点应用均成功连接 MySQL、Redis、MeiliSearch，Flyway 验证 23 个迁移且 schema 保持 v23。两节点分别经 SNI HTTPS 验证首页最新/翻页/热门、文章列表与详情、旧 ID 跳转、专栏、搜索、项目及实际图片均返回预期状态（`200`，旧 ID 首次为 `302` 后跟随为 `200`）；实际域名文章回归也为 `200`。文章引导数据已确认包含评注创建时间字段 `createdAt`。
**回滚基线**：`v2.8.0`

### Changed

- 已有阅读评注采用更紧凑的书籍批注式排版：正文使用较小的衬线字体与常规字重，引用文字下方紧贴一条细的分类色横线，保留与评注类型一致的左侧色线。
- 编辑已有评注复用新建评注的编辑框，统一评注类型、可见范围与取消/保存操作布局；卡片页脚以流式布局在左侧显示类型、可见范围和创建时间，右侧提供操作按钮。

### Added

- 本人评注增加删除操作，并在实际删除前要求确认；服务端既有归属校验继续限制为仅删除本人评注。

### Compatibility

- 无数据库迁移、API 或部署配置变更；既有评注继续使用已保存的颜色值分类，回滚基线为 `v2.8.0`。

## [v2.8.0] - 2026-08-20

**Tag**：`v2.8.0`
**Commit**：`65d1b9de54cc5cf23eeae95b66cb7ad72dde061f`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-20T08:57:54Z`；应用节点 `2026-08-20T09:01:02Z`
**验收**：两节点部署记录与完整 SHA 一致；数据节点完整 Compose 服务、应用节点 Compose 服务与 NFS 图片挂载均正常；Flyway 校验 23 个迁移并确认 schema 已是 v23，MySQL、Redis、MeiliSearch 连接正常。两节点分别经 SNI HTTPS 验证首页最新/翻页/热门、文章列表与详情、旧 ID 跳转、专栏、搜索、项目及文章实际图片均返回预期状态（`200`，旧 ID 首次为 `302` 后跟随为 `200`）；实际域名回归亦为 `200`。
**回滚基线**：`v2.7.0`

### Changed

- 阅读批注编辑框改为紧凑操作行：移除标题行，将评注类型、可见范围、取消与保存合并到文本框下方；在最窄侧栏宽度仍保持单行。
- 评注类型改为向上展开的自定义菜单，避免固定在侧栏底部的编辑框发生裁切；菜单及已选项按分类颜色呈现。
- 已有评注卡片在页脚展示与划线颜色一致的分类标签：蓝色「补充说明」、黄色「重点摘录」、绿色「实践结论」、红色「疑问待办」。

### Fixed

- 禁用根页面纵向 overscroll，避免高强度滚动时浏览器橡皮筋效果使固定批注侧栏与正文产生视觉脱离。

### Compatibility

- 无数据库迁移、API 或部署配置变更；既有评注继续复用已保存的颜色值映射分类，可回滚至 `v2.7.0`。

## [v2.7.0] - 2026-08-20

**Tag**：`v2.7.0`
**Commit**：`5ea0847883df73233fff350f7cad0efa0e5fa931`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-20T08:16:00Z`；应用节点 `2026-08-20T08:18:00Z`
**验收**：两节点版本与完整 SHA 一致（`5ea0847`）；MySQL（HikariPool/Flyway）、Redis、MeiliSearch 连接正常，应用日志无 Flyway/连接错误（仅有公网扫描器请求不存在路径的 404 噪声）；两节点 SNI HTTPS 查询回归（首页、翻页、文章详情、专栏、搜索、图片）及实际域名 HTTPS 均为 `200`，应用节点 NFS 图片可读
**回滚基线**：`v2.6.0`

### Added

- 阅读批注侧栏新增「跟随/紧凑」两种展示模式切换控件（默认跟随型）：跟随型下评注卡片钉在对应划线高度，随正文滚动联动；紧凑型为铺开列表不联动。
- 点击评注卡片可定位正文：自动滚动到对应划线位置，卡片边框与正文划线框边框同步加深表示选中；再次点击取消选中。点击正文「评注」标签与点击卡片双向同步选中态。

### Changed

- 屏幕断点重构为两档：手机屏（≤768px）与 PC 屏（≥769px），删除 1600px 中屏/大屏细分；PC 屏统一并排布局，侧栏 fixed 浮在 container 右沿内侧（`right: 10vw`），宽度随屏宽 `clamp(240px, 24vw, 360px)` 自适应。
- 侧栏打开时整体横向不再收缩：container 保持与关闭时一致的 `max-width: 80vw`，正文 `1fr` 填满剩余空间，不再被硬限 980px。
- 侧栏顶部与文章卡片顶部齐平（`top: 92px`），不再紧贴导航栏上沿；底部保留约 36px 留白。
- 正文文字到侧栏的横向间距收窄（右 padding `0.875vw` + grid gap `0.5vw`）。
- 侧栏关闭时原地立即消失（无平移过渡），打开时淡入。
- 悬浮阅读工具栏（目录/评论/主题/顶部）位置不再随侧栏开关改变。

### Fixed

- 批注侧栏默认不再自动打开：移除 localStorage 偏好记忆，每次进入文章页侧栏保持关闭，需主动点击工具栏「评论」按钮展开。

## [v2.6.0] - 2026-08-20

**Tag**：`v2.6.0`
**Commit**：`02c4e87d9908c7c2a9a981c3c0809ff0d8171b4e`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-20T02:40:22Z`；应用节点 `2026-08-20T02:42:04Z`
**验收**：两节点 Socket、完整 Compose 服务与应用节点 NFS 挂载正常；应用日志无 WARNING，MySQL、Redis、MeiliSearch 与 Flyway 均正常；两节点 SNI HTTPS 查询回归及实际域名 HTTPS 均为 `200`（首页最新/热门及翻页、文章列表与详情、旧 ID 跳转、专栏、搜索、项目和文章图片）
**回滚基线**：`v2.5.0`

### Fixed

- 统一至少 1600px 宽屏阅读页的批注工具栏与 360px 批注栏坐标；工具栏固定在批注栏外侧，不再因本地与远程浏览器的视口宽度差异落入不同的布局基准。
- 阅读时固定批注栏位置，并将批注卡片改为栏内静态列表；文章滚动不再重排、淡出或隐藏批注卡片，长列表仅在批注栏内部滚动。

### Compatibility

- 无数据库迁移、API 或部署配置变更；仅调整宽屏阅读页前端布局。验收失败时可回滚至 `v2.5.0`。

## [v2.5.0] - 2026-08-20

**Tag**：`v2.5.0`
**Commit**：`ee4068d91a25d44dc217f0ddfb5dfc1e8c2e1126`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-20T02:22:21Z`；应用节点 `2026-08-20T02:24:41Z`
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过（首页最新/热门及翻页、文章列表与详情、旧 ID 跳转、专栏、搜索、项目和文章图片）；实际域名 HTTPS `200`
**回滚基线**：`v2.4.0`

### Fixed

- 修复文章正文内的直线划线在加粗等内联文本节点交界处出现断口：去除分段标记的横向内边距，并禁用字形避让，使同一选区的直线视觉连续。

### Compatibility

- 无数据库迁移、API 或部署配置变更；仅调整前端划线渲染样式。可在验收失败时回滚至 `v2.4.0`。

## [v2.4.0] - 2026-08-19

**Tag**：`v2.4.0`
**Commit**：`e14e1860ef7e907cbd97fa1a4ac44d5b3539fdae`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-19T11:04:10Z`；应用节点 `2026-08-19T11:06:44Z`
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过（首页最新/热门及翻页、文章列表与详情、旧 ID 跳转、专栏、搜索、项目和文章图片）；实际域名 HTTPS `200`
**回滚基线**：`v2.3.0`

### Changed

- 优化文章阅读页的划线评论布局：首次进入默认收起批注侧栏，并记住用户显式的开关偏好；769–1599px 宽度将侧栏排到正文之后，避免压缩阅读行宽。
- 在至少 1600px 的宽屏上，以 980px 正文、360px 批注栏的居中双栏阅读轨道展示；批注栏随视口高度延展，阅读工具栏保持可用并移至批注栏外侧。

### Compatibility

- 无数据库迁移、API 或部署配置变更。已有用户的批注侧栏开关偏好会继续保留；未保存偏好的用户将使用默认收起状态。可在验收失败时回滚至 `v2.3.0`。

## [v2.3.0] - 2026-08-19

**Tag**：`v2.3.0`
**Commit**：`c656ce16a5c508e18f6a7a0666c987328aa25710`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-19T08:5xZ` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过（首页/文章详情/搜索/文章图片）；数据节点 Flyway V23 已执行，`persistent_logins` 表已删除
**回滚基线**：`v2.2.0`

### Changed

- Flyway V23 删除 `persistent_logins` 表：v2.1.14 remember-me 已改用 `TokenBasedRememberMeServices`（自包含签名 cookie），不再读写该表，彻底清除残留技术债。同步清理 `SecurityConfig` 注释与 `database-schema.md` 中的 persistent_logins 引用。

### Compatibility

- 新增 Flyway V23 迁移，仅向前执行（`DROP TABLE`）；表已无代码引用，删除无功能影响。若回滚到 `v2.1.13`（`PersistentTokenBasedRememberMeServices`），需先手动 `CREATE TABLE persistent_logins`（V13 不会重跑）。可在验收失败时回滚至 `v2.2.0`。

## [v2.2.0] - 2026-08-19

**Tag**：`v2.2.0`
**Commit**：`e001e70063f6976e9ee3a3805b10118fc273ceb0`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点于 `2026-08-19T08:35Z`、应用节点于 `2026-08-19T08:38Z` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过（首页最新/热门及翻页、文章列表与详情、旧 ID 跳转、专栏、搜索、项目和文章图片）
**回滚基线**：`v2.1.14`

### Added

- 新增 `docs/architecture/bytedepth-system-architecture.html`：以自包含 HTML/SVG 展示当前生产双机拓扑、私网数据服务、NFS 图片共享、Obsidian API 同步，以及 Spring Boot DDD 模块依赖方向。

### Compatibility

- 纯文档新增，无数据库迁移、API 或部署配置变更；发布后可回滚至 `v2.1.14`。

## [v2.1.14] - 2026-08-19

**Tag**：`v2.1.14`
**Commit**：`7bd57ca60ea80c02230152fb3eb1bf5743b88660`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-19T08:xxZ` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过（首页最新/热门及翻页、文章列表与详情、专栏、搜索、项目、文章图片）
**回滚基线**：`v2.1.13`

### Fixed

- 修复「记住30天」仍频繁被踢下线（尤其第二天）：`PersistentTokenBasedRememberMeServices` 每次 remember-me 自动登录轮换 token，session 过期（60m）后浏览器并发请求各自用旧 cookie 触发盗用检测，误删 `persistent_logins` 该用户全部记录导致强制登出。改用 `TokenBasedRememberMeServices`，cookie 自包含 `user + expiry + HMAC` 签名，不查库、不轮换、无并发竞态；30 天有效期与 SameSite=Lax/Secure/HttpOnly 不变，改密码仍使旧 cookie 失效。删除 `PersistentTokenRepositoryConfiguration` 与 `JdbcTokenRepositoryImpl` 依赖（`persistent_logins` 表保留不动）。

### Changed

- `application.yml` 新增 `server.forward-headers-strategy: native`：nginx 终止 SSL 后反代 HTTP，开启后 Tomcat 信任 `X-Forwarded-Proto`，`request.isSecure()`/重定向 https 正确（原缺此配置，应用自认 HTTP）。

### Compatibility

- 无数据库迁移或 API 变更；`persistent_logins` 表保留不动（不再被读写，可后续手动清理）。可在验收失败时回滚至 `v2.1.13`。

## [v2.1.13] - 2026-08-14

**Tag**：`v2.1.13`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v2.1.12`

### Added

- 数据库表结构知识库 `docs/architecture/database-schema.md`：包含 Mermaid ER 概览图、19 张表的逐字段说明（列名/类型/约束/索引）、表间关系基数对照表、Flyway V1-V22 迁移版本与表结构变更映射。已与线上生产 MySQL 实际 DDL 二次校对。

### Compatibility

- 纯文档新增，无功能变化；`docs/README.md` 加入导航入口。可在验收失败时回滚至 `v2.1.12`。

## [v2.1.12] - 2026-08-14

**Tag**：`v2.1.12`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v2.1.11`

### Fixed

- 修复通过左侧专栏导航切换文章后页面布局错乱：`series-navigation.js` 替换 `#post-article` 后，旧 `annotation.js` 的 DOM 引用全部失效但未重新初始化。改造 `annotation.js` 暴露 `window.initAnnotations()`，将 `document`/`window` 级监听器改为具名函数并注册 cleanup，重新初始化前先移除旧监听器避免重复绑定。`series-navigation.js` 在替换文章后提取新批注数据并调用 `initAnnotations()` 重新绑定。

### Compatibility

- 无数据库迁移或 API 变更；纯前端 JS 改造。可在验收失败时回滚至 `v2.1.11`。

## [v2.1.11] - 2026-08-13

**Tag**：`v2.1.11`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v2.1.10`

### Fixed

- 文章阅读页批注侧栏默认打开（v2.1.9 引入）对已访问用户未生效：`annotation.js` 以无内容指纹的裸路径引用，Service Worker（cache-first）持续提供旧版缓存。升级 `CACHE_NAME` 至 `bytedepth-v7`，activate 时清除旧缓存、强制拉取新版 `annotation.js`。

### Compatibility

- 无数据库迁移或 API 变更；Service Worker 缓存版本升级，首次访问新版本后自动清除旧缓存。可在验收失败时回滚至 `v2.1.10`。

## [v2.1.10] - 2026-08-13

**Tag**：`v2.1.10`
**Commit**：`c29dad9cf85ed255f0ca4cfd28e71b596cae4bb2`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T16:15Z` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过
**回滚基线**：`v2.1.9`

### Added

- 后台「文章管理」列表中的文章标题改为超链接，点击可在新标签页打开已发布文章（`/posts/{slug}`）；`ListAllPostsQryExe` 补齐 `PostDTO.slug` 字段填充。

### Compatibility

- 无数据库迁移或 API 变更；可在验收失败时回滚至 `v2.1.9`。

## [v2.1.9] - 2026-08-13

**Tag**：`v2.1.9`
**Commit**：`e70d0c6bad5400a2b5aed725bd942c53a8fc281a`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T16:04Z` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过
**回滚基线**：`v2.1.8`

### Added

- 文章阅读页批注侧栏默认打开：首次访问时侧栏自动展开，便于查看和创建划线评论；已关闭过的用户保持上次偏好（localStorage 记忆）。

### Fixed

- 后台多列表页查询过滤栏布局修复：筛选字段（如「文章 ID」「用户 ID」）现在水平排列（一行），而非垂直堆叠（一列）。

### Compatibility

- 无数据库迁移或 API 变更；`annotation.js` 的 `readSidebarState` 默认值从 `false` 改为 `true`，`filter-bar.html` 的 `<form>` 增加 flex 布局样式。可在验收失败时回滚至 `v2.1.8`。

## [v2.1.8] - 2026-08-13

**Tag**：`v2.1.8`
**Commit**：`414f59773d20388336898c2e81aff93d2ef1ce01`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T15:53Z` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过
**回滚基线**：`v2.1.6`

### Fixed

- 修复 v2.1.7 部署失败：`AnnotationRecalculator` 未标注 `@Component`，导致 `UpdatePostCmdExe` 注入失败，应用启动报 `Parameter 3 of constructor...required a bean of type 'AnnotationRecalculator' that could not be found`。加上 `@Component` 后 Spring 自动扫描并注册该 Bean。

### Compatibility

- 无数据库迁移或 API 变更；可在验收失败时回滚至 `v2.1.6`。

## [v2.1.7] - 2026-08-13

**Tag**：`v2.1.7`
**Commit**：`e888b9c541eb622a4f0b0d3d1a9d9d1e36794082`（未部署）
**部署**：❌ 部署失败——`AnnotationRecalculator` 未标注 `@Component`，Spring 无法注入，应用启动后立即退出（502）；修复见 v2.1.8。
**回滚基线**：`v2.1.6`

### Fixed

- 文章内容变更后批注/划线偏移失效问题：`UpdatePostCmdExe` 在内容编辑时，基于字符级 Diff 信息重算所有批注的 `startOffset`/`endOffset`。批注范围内的文本在新内容中被完全删除时，该批注标记为逻辑删除（`deleted = true`），前台查询不再展示。新增 Flyway V22 迁移 `post_annotation.deleted` 列。引入 `java-diff-utils` 库。

### Compatibility

- 新增 Flyway V22 迁移，仅向前执行；已部署迁移后若需回滚代码，应使用兼容 V22 版本。`annotationRepository.findByPostId` 返回所有批注（含已删除的），`findVisibleByPostId` 加 `AND deleted = 0` 过滤。可在验收失败时回滚至 `v2.1.6`。

## [v2.1.6] - 2026-08-13

**Tag**：`v2.1.6`
**Commit**：`dd406bc3e6cc576bc9d716368ca9455175e900d6`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T08:20Z` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过；两节点旧 `docs/routes.md` / `docs/ops.md` 已清理，新位置 `docs/architecture/routes.md` / `docs/security/ops.md` 就位
**回滚基线**：`v2.1.5`

### Changed

- docs/ 目录重新归置：`docs/routes.md` 移入 `docs/architecture/routes.md`，`docs/ops.md` 移入 `docs/security/ops.md`。docs/ 根目录现在只保留入口 `README.md`，全部文档归入分类子目录。同步更新 README、AGENTS、ubiquitous-language、annotation-write-permissions 与 ops 内部链接。

### Compatibility

- 纯文档移动，无功能变化；文档相对链接已同步更新。可在验收失败时回滚至 `v2.1.5`。

## [v2.1.5] - 2026-08-13

**Tag**：`v2.1.5`
**Commit**：`15e2c1a19a4be7cb557c2152dd2992d5cb61637e`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T08:07Z` 完成
**验收**：两节点 SNI HTTPS `200`；查询回归全部通过；根目录旧 `pmd-ruleset.xml` / `.githooks/` 已清理，`config/pmd/` / `config/git-hooks/` 就位
**回滚基线**：`v2.1.4`

### Changed

- 新增 `config/` 目录集中存放构建工具配置：`pmd-ruleset.xml` 移入 `config/pmd/pmd-ruleset.xml`，`.githooks/pre-commit` 移入 `config/git-hooks/pre-commit`。`pom.xml` 中 ruleset 路径与 `scripts/configure-git-hooks.sh` 的 hooksPath 同步更新。根目录散落文件减少 2 个。

### Compatibility

- 纯配置文件重排，`pom.xml` 引用路径已同步更新，`configure-git-hooks.sh` 的 hooksPath 已同步更新，不影响功能。可在验收失败时回滚至 `v2.1.4`。

## [v2.1.4] - 2026-08-13

**Tag**：`v2.1.4`
**Commit**：`a4b8923209dbcfad60f878b8bda9c50344d3f85d`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T07:51Z` 完成
**验收**：两节点 SNI HTTPS 首页 `200`；查询回归通过；两节点根目录旧 `.env.example` 已清理，`deploy/.env.example` 就位
**回滚基线**：`v2.1.3`

### Changed

- 环境变量模板统一到 `deploy/`：根目录 `.env.example` 移入 `deploy/.env.example`，与现有的 `deploy/.env.external.example` 并列。`deploy/README.md` 中 `cp .env.example .env` 同步更新为 `cp deploy/.env.example .env`。

### Compatibility

- 纯部署模板文件移动，无服务定义或功能变化；`cp` 命令路径需改为 `deploy/.env.example`。可在验收失败时回滚至 `v2.1.3`。

## [v2.1.3] - 2026-08-13

**Tag**：`v2.1.3`
**Commit**：`67339ba92291e588de5990e4071fa6c724798cf8`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T07:39Z` 完成
**验收**：两节点 SNI HTTPS 首页返回 `200`；首页最新/热门及翻页、文章列表与详情、旧 ID 跳转、专栏、搜索、项目回归全部通过，真实文章图片（svg/jpg）两节点均 `200`；数据节点根目录旧 `docker-compose.yml`/`deploy.sh`/`nginx/` 残留已清理，应用节点旧配置亦已清理
**回滚基线**：`v2.1.0`

### Fixed

- 修复 v2.1.2 引入的部署故障：`deploy/ctl.sh` 为各部署模式显式指定 Compose 项目名（`-p`）。此前 compose 文件移入 `deploy/` 后，Docker Compose 默认以首个 `-f` 文件所在目录名作为项目名，单机/数据节点项目名从历史 `bytedepth` 变为 `deploy`，compose 将其视为全新项目重建容器，与既有 `bytedepth-*` 容器端口冲突（`Bind for 10.0.4.15:8081 failed`）。现显式固定：单机/数据节点 `-p bytedepth`、应用节点 `-p deploy`，保证 compose 识别并升级既有容器。

### Compatibility

- 无服务定义语义变化、无数据库迁移或 API 变更；`deploy/ctl.sh` 现在对三种部署模式统一加载根目录 `.env` 并固定历史项目名。可在验收失败时回滚至 `v2.1.0`。

## [v2.1.2] - 2026-08-13

**Tag**：`v2.1.2`
**Commit**：`ce02a08`（未部署）
**部署**：❌ 部署失败——compose 项目名从历史 `bytedepth` 变为 `deploy`，新容器与既有 `bytedepth-*` 容器端口冲突（`Bind for 10.0.4.15:8081 failed`）；已清理误建容器，修复见 v2.1.3。
**回滚基线**：`v2.1.0`

### Fixed

- 修复 v2.1.1 引入的部署故障：`deploy/ctl.sh` 显式指定 `--env-file .env`。此前 compose 文件移入 `deploy/` 后，Docker Compose 的项目目录随之变为 `deploy/`，不再默认读取仓库根目录的 `.env`，导致 `DB_PASSWORD`/`REDIS_PASSWORD` 等变量缺失、`docker compose up` 失败。

### Compatibility

- 无服务定义语义变化、无数据库迁移或 API 变更；`deploy/ctl.sh` 现在对三种部署模式统一加载根目录 `.env`。可在验收失败时回滚至 `v2.1.0`。

## [v2.1.1] - 2026-08-13

**Tag**：`v2.1.1`
**Commit**：`3dad4f1`（未部署）
**部署**：❌ 部署失败——`deploy/ctl.sh` 未显式加载根目录 `.env`，数据节点 `docker compose up` 阶段报 `DB_PASSWORD is missing`；按不可变 Tag 规则弃用该版本，修复见 v2.1.2。
**回滚基线**：`v2.1.0`

### Changed

- Docker 部署文件收敛到 `deploy/` 单一目录：`docker-compose.yml` 移入 `deploy/docker-compose.single-host.yml`，`nginx/nginx.conf` 移入 `deploy/nginx/nginx.conf`；删除废弃的根目录 `deploy.sh`（`git pull main` 旧发布方式）。
- 新增 `deploy/ctl.sh` 统一入口，按 `BYTEDEPTH_DEPLOY_MODE` 自动选择正确的 Compose 文件；`bootstrap-ops-deploy.sh` 统一经 `ctl.sh` 执行。此前应用节点裸跑 `docker compose` 会误读单机版编排并误报 `MEILI_MASTER_KEY` 缺失，收敛后从结构上消除该误读。

### Fixed

- 修复 `AdminAnalyticsControllerTest.toDateFormat_within2Days_returnsHourFormat` 时间敏感的 flaky 测试：原使用 `LocalDateTime.now()`，在 0:00–10:00 运行时 `now-10h` 跨天导致断言失败，改为固定时间戳。

### Compatibility

- 纯部署文件重排，无服务定义语义变化，无数据库迁移或 API 变更；`deploy-release.sh` → `bootstrap-ops-deploy.sh` 部署链路不变，服务器 checkout 新 tag 后自动使用新目录结构。可在验收失败时回滚至 `v2.1.0`。

## [v2.1.0] - 2026-08-12

**Tag**：`v2.1.0`
**Commit**：`4b8a94816054e029515eb38eb28f9ea4086bf3a2`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-13T06:42Z` 完成
**验收**：两节点 SNI HTTPS 首页返回 `200`；首页最新/热门及翻页、文章列表与详情、旧 ID 跳转、专栏、搜索、项目和真实文章图片（svg/jpg）回归全部通过；两节点应用日志无 Flyway/MySQL/Redis/MeiliSearch 连接错误
**回滚基线**：`v2.0.0`

### Added

- 首页标语轮播从 20 条扩展至 120 条，新增 100 条覆盖 SOLID 设计原则、架构原则、分布式系统谬误、安全原则、API 设计、测试哲学、数据库设计、运维工程等主题。

### Compatibility

- 纯前端静态变更，无数据库迁移或 API 变更；可在验收失败时回滚至 `v2.0.0`。

## [v2.0.0] - 2026-08-12

**Tag**：`v2.0.0`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.10.0`

### Changed

- 重构文章阅读批注体验：桌面端侧栏与正文并排浏览，关闭时保留原有紧凑阅读布局。
- 评注卡片突出评论正文；公开范围、编辑与删除收敛为弱化的单行辅助操作，编辑改为卡片内原地完成。
- 评注以与划线颜色一致的引用竖线标识，去除干扰性圆点；正文与侧栏评注位置同步，进入或离开侧栏内容区时平滑出现、离开。
- 评注框、角标、划线与侧栏开关交互增加浏览器端回归覆盖，避免静态资源或滚动定位回退。
- 点击正文评注触发点时，仅当再次点击同一批注才回收侧栏；切换到不同批注时保持打开并高亮聚焦当前卡片（彩色左条 + 轻染背景）。
- 宽屏批注侧栏打开时，正文左侧预留避让专栏收起按钮的间距，避免按钮遮挡正文。
- 划线与评论写操作（删除、创建划线）失败时向用户显式反馈，不再静默。

### Fixed

- 自托管 Google Fonts（woff2 随站点静态资源分发），消除 fonts.gstatic.com 文件轮换导致的 404 与外部依赖。
- 修复中屏（769–1359px）布局下评注卡片被离场逻辑整体隐藏的问题，展开为常规可读列表。
- 升级 Service Worker 缓存版本以清除仍引用外部字体的旧 HTML 缓存。

### Compatibility

- 无新增数据库迁移；现有划线与评论数据保持兼容。
- 本次为阅读批注交互与视觉的重大迭代，客户端应加载带内容指纹的最新静态资源。

## [v1.10.0] - 2026-08-11

**Tag**：`v1.10.0`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.9.0`

### Added

- 文章阅读页新增可开关的划线评论侧栏；侧栏打开时可集中查看、创建、编辑和删除自己的划线评论，关闭时保留紧凑划线交互。
- 支持匿名读者划线：浏览器以 HttpOnly、Secure、SameSite Cookie 维护归属，数据库只保存其 SHA-256 摘要。
- 划线默认仅自己可见；带评论的批注默认公开，并可改为仅自己可见。

### Fixed

- 消除 Java 25 下 Maven、PMD、Mockito、Netty 与 Spring Security 的构建、测试告警；Redis 运维与限流实现迁移至非弃用 API。
- 修复限流规则未配置时被误判为 Redis 故障的问题，未配置规则现在安全跳过。

### Compatibility

- 新增 Flyway V21，为 `post_annotation` 增加匿名归属和可见性字段，并允许纯划线不填写评论；迁移仅向前执行。
- 已部署迁移后不可直接回滚数据库结构；若需回滚应用代码，应使用能兼容 V21 的版本。

## [v1.9.0] - 2026-08-11

**Tag**：`v1.9.0`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.8.0`

### Added

- 文章阅读页新增可开关的划线评论侧栏；侧栏打开时可集中查看、创建、编辑和删除自己的划线评论，关闭时保留紧凑划线交互。
- 支持匿名读者划线：浏览器以 HttpOnly、Secure、SameSite Cookie 维护归属，数据库只保存其 SHA-256 摘要。
- 划线默认仅自己可见；带评论的批注默认公开，并可改为仅自己可见。

### Changed

- 批注查询只返回公开记录和当前读者自己的私有记录，接口不再暴露批注作者用户 ID。

### Compatibility

- 新增 Flyway V21，为 `post_annotation` 增加匿名归属和可见性字段，并允许纯划线不填写评论；迁移仅向前执行。
- 已部署迁移后不可直接回滚数据库结构；若需回滚应用代码，应使用能兼容 V21 的版本。

## [v1.8.0] - 2026-08-11

**Tag**：`v1.8.0`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.7.4`

### Added

- 后台文章、评论、分类、标签、专栏、用户与访问日志列表统一接入可复用的服务端查询过滤栏；分页查询可保留筛选条件。
- 分类树筛选保留父级路径；用户管理扩展为全量用户并支持状态筛选；专栏与文章筛选继续遵守作者归属权限。
- 新增前端 Jest 测试基础设施与后台过滤组件配置 DTO。

### Fixed

- 精确识别 `172.16.0.0/12` 私有网段，避免将 `172.32.0.0/12` 之外的公网地址误判为内网。
- 限流页面模板缓存使用 `volatile`，保证并发读取的可见性。
- PMD 升级至支持 Java 25 的版本，并迁移项目规则集；Maven 使用仓库级无凭据镜像配置。

### Compatibility

- 无数据库迁移或破坏性 API 变更；可在验收失败时回滚至 `v1.7.4`。

## [v1.7.4] - 2026-08-11

**Tag**：`v1.7.4`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.7.3`

### Fixed

- remember-me 持久登录 Cookie 显式设置 `SameSite=Lax`，限制跨站请求自动携带该长期凭证。

### Compatibility

- 无数据库迁移或 API 变更；既有 remember-me Cookie 在后续成功登录或自动登录轮换时获得该属性，可在验收失败时回滚至 `v1.7.3`。

## [v1.7.3] - 2026-08-11

**Tag**：`v1.7.3`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.7.2`

### Fixed

- 修复搜索结果页在 Thymeleaf/Spring EL 安全限制下无法渲染的问题；搜索请求不再返回 `200` 后中断连接。

### Compatibility

- 无数据库迁移或 API 变更；可在验收失败时回滚至 `v1.7.2`。

## [v1.7.2] - 2026-08-11

**Tag**：`v1.7.2`
**Commit**：（发布后由受控发布工具回填）
**部署**：（待验收）
**回滚基线**：`v1.7.1`

### Fixed

- 批注弹框与提示框改为相对视口定位，修复页面滚动后划线选区与弹框坐标系不一致、弹框可能出现在视口外的问题。
- 批注弹框增加视口上下边界限制，并扩大输入框、颜色选择与提示框尺寸，提升批注编辑可用性。

### Compatibility

- 无数据库迁移或 API 变更；可在验收失败时回滚至 `v1.7.1`。

## [v1.7.1] - 2026-08-11

**Tag**：`v1.7.1`
**Commit**：`8cda6d20e94d0cf5192ae5850d78fed6ed8ad74c`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点与应用节点均于 `2026-08-11T03:1xZ` 完成
**验收**：两节点 SNI HTTPS 首页与文章详情页均返回 `200`；Flyway 补跑 V19/V20 迁移成功（now at version v20，`page_view_log`/`post_annotation` 表已创建）；批注 API 返回 `200` 空数组；`page_view_log` 已有真实访问数据；首页/文章/专栏/搜索/项目/图片查询回归全部通过
**回滚基线**：`v1.7.0`

### Fixed

- **关键修复**：Spring Boot 4 将 Flyway 自动配置移入 `spring-boot-flyway` 模块，此前缺失导致 V19（page_view_log）/V20（post_annotation）迁移从未执行。添加依赖后 Flyway 迁移恢复运行（已验证 20 个迁移全部执行）
- `PostRepositoryIT` 修复：`Post.create` 补充 `authorId` 与唯一 `slug`，适配 schema 约束

### Compatibility

- 无数据库迁移变更；部署 v1.7.1 后 Flyway 会补跑 V19/V20，创建 `page_view_log` 与 `post_annotation` 表
- 可在验收失败时回滚至 `v1.7.0`

## [v1.7.0] - 2026-08-11

**Tag**：`v1.7.0`
**Commit**：（发布后回填）
**部署**：（待验收）
**回滚基线**：`v1.6.0`

### Added

- 文章批注功能：在文章阅读页选中文本 → 弹出批注框 → 多色高亮 → 悬停显示批注 → 作者可删除
- 新增 `post_annotation` 表（Flyway V20），按正文文本偏移存储批注
- `AnnotationController` REST API：GET 公开列表、POST 需登录创建、DELETE 仅作者
- 批注领域校验（文本长度、颜色白名单、偏移边界）失败返回 400

### Changed

- 版本升级至 `1.7.0`（MINOR，向后兼容）

### Compatibility

- 新增 Flyway V20 迁移，不含破坏性变更；可在验收失败时回滚至 `v1.6.0`

## [v1.6.0] - 2026-08-10

**Tag**：`v1.6.0`
**Commit**：（发布后回填）
**部署**：（待验收）
**回滚基线**：`v1.5.3`

### Added

- 页面访问统计：新增 `page_view_log` 表，通过 `PageViewInterceptor` 自动记录首页、关于页、文章列表、专栏、搜索、项目、版本发布、个人主页等公开页面的访问情况
- 新增 `PageViewStatsPort` 与 `MyBatisPageViewStatsAdapter`，提供页面排名、国家分布、趋势与下钻分析
- 管理后台 `/admin/analytics` 支持「📄 文章统计 / 🗂 页面统计」维度切换，数据由前端 AJAX 按维度拉取
- 新增 `PageViewEventHandler` 异步消费 `PageViewedEvent`，复用 `GeoIpService` 解析 IP 地理位置

### Changed

- 版本升级至 `1.6.0`（MINOR，向后兼容）

### Compatibility

- 新增 Flyway V19 迁移，不含破坏性变更；可在验收失败时回滚至 `v1.5.3`

## [v1.5.3] - 2026-08-10

**Tag**：`v1.5.3`
**Commit**：`82d50a80acb4c1c136aaf1cfd67e0bc2f7b6c194`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-10T04:15Z`；应用节点 `2026-08-10T04:17Z`
**验收**：两节点 SNI HTTPS 首页与关于页均返回 `200`；关于页技术栈显示 Java 25 / Spring Boot 4；首页最新/热门、文章列表与详情、旧 ID 跳转（302→200）、专栏、搜索、项目和文章图片查询回归全部通过
**回滚基线**：`v1.5.2`

### Fixed

- 关于页（`/about`）技术栈文案：Java 21 → Java 25、Spring Boot 3 → Spring Boot 4
- 项目文档与 `AGENTS.md` 的 JDK 版本说明统一更新为 Java 25（Maven 指南、架构概览、代码质量、工程陷阱）

### Compatibility

- 无数据库迁移；可在验收失败时回滚至 `v1.5.2`

## [v1.5.2] - 2026-08-10

**Tag**：`v1.5.2`
**Commit**：`630cc572fa50ef792859ed5007b90d35312d003e`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-10T03:55Z`；应用节点 `2026-08-10T03:57Z`
**验收**：两节点容器健康、应用日志无 Flyway/MySQL/Redis/MeiliSearch 错误；SNI HTTPS 首页最新/热门及翻页、文章列表与详情、旧 ID 跳转（302→200）、专栏列表与详情、搜索、项目和真实文章图片均返回 `200`
**回滚基线**：`v1.5.1`

### Fixed

- 修复 Spring Boot 4.1 下 `@WebMvcTest` 切片测试无法运行：后台相关测试导入 `SecurityConfig` 提供 `springSecurityFilterChain`，补全 `RateLimitPort` / `RateLimitProperties` / `PersistentTokenRepository` mock；补齐 `Import` 与 `ThymeleafSecurityHandlerConfig` import
- 未认证访问后台的断言对齐真实行为：期望 302 重定向到 `/login`（此前断言 4xx）
- 新增 `ThymeleafSecurityExpressionHandler` 与 `SecurityMockMvcConfig`：恢复 `thymeleaf-extras-springsecurity6` 在 Spring Security 7 下的 `sec:authorize` 模板渲染，以及 Boot 4 `@WebMvcTest` 下 `@WithMockUser` 认证生效
- 更新 `verify-changed-coverage.sh` 使用 JDK 25（项目编译目标已升级）

### Compatibility

- 无数据库迁移；可在验收失败时回滚至 `v1.5.1`
- 解决 v1.5.0 标注的"thymeleaf-extras-springsecurity6 尚不兼容 Spring Security 7"问题

## [v1.5.1] - 2026-08-07

**Tag**：`v1.5.1`
**Commit**：`9a41fb496dc60e4cadb833278d02f0f76aca3b2d`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-07T14:36:xxZ`；应用节点 `2026-08-07T14:38:xxZ`
**验收**：两节点 Compose 服务运行；SNI HTTPS 首页及最新/热门分页、文章与旧 ID 跳转、专栏、搜索、项目和真实文章图片均为 `200`；Java 25 + Spring Boot 4.1 生产可用
**回滚基线**：`v1.4.0`

### Fixed

- 修复 Dockerfile：`-DskipTests` → `-Dmaven.test.skip=true`，跳过测试编译避免 Docker 构建失败

## [v1.5.0] - 2026-08-07

**Tag**：`v1.5.0`
**Commit**：`5f98c84de4e8ea5be273eeec104c6af580645dcf`
**部署**：Docker 构建失败（Dockerfile 未跳过测试编译），未部署
**回滚基线**：`v1.4.0`

### Changed

- Java 17 → 25（编译/运行目标）
- Spring Boot 3.2.5 → 4.1.0（Spring Framework 7.0.8, Spring Security 7.1.0）
- MyBatis-Plus 3.5.5 → 3.5.17（spring-boot4-starter），移除 PaginationInnerInterceptor
- Lombok 1.18.30 → 1.18.40
- Testcontainers 1.20.1 → 1.20.9
- Bucket4j 8.14.0 → 8.19.0
- Commonmark 0.21.0 → 0.30.0
- ArchUnit 1.4.2 → 1.5.0
- Dockerfile 构建/运行镜像升级至 Java 25

### Fixed

- SecurityConfig: @MockBean → @MockitoBean, AntPathRequestMatcher → PathPatternRequestMatcher
- DaoAuthenticationProvider: 构造函数注入替代已移除的 setUserDetailsService()
- RedisURI: setPassword() → setAuthentication()（Lettuce 7.x API 变更）
- 测试 Mapper 调用: any() → any(XxxDO.class)（MyBatis-Plus 3.5.17 批量方法重载）

### Compatibility

- 无数据库迁移；可在验证失败时回滚至 `v1.4.0`
- 注意：thymeleaf-extras-springsecurity6 3.1.5.RELEASE 尚不兼容 Spring Security 7，@WebMvcTest 切片测试中 sec:authorize 模板渲染可能失败，生产环境不受影响

## [v1.4.0] - 2026-08-07

**Tag**：`v1.4.0`
**Commit**：`a0aa9c8fab6639e922729664b1e5d3f53c4cf083`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-07T10:11:14Z`；应用节点 `2026-08-07T10:15:00Z`
**验收**：两节点 Socket active、完整 Compose 服务运行；SNI HTTPS 首页及最新/热门分页、文章与旧 ID 跳转、专栏、搜索、项目和真实文章图片均为 `200`
**回滚基线**：`v1.3.0`

### Changed

- PostController 辅助方法提取到 WebUtils 和 SecurityUtils，Controller 从 263 行降至 171 行。
- 限流页面 HTML/CSS/JS 从 Java 字符串提取到 classpath 模板文件。
- 模块级 README 覆盖 5 个模块。
- 新增 docs/routes.md 路由一览文档。

### Fixed

- PMD 违规：配置自定义 ruleset 排除 UnusedPrivateField 假阳性，修复 domain/app/infrastructure/adapter 层共 18 个真实违规，所有模块 PMD 通过。
- MeiliSearchPostIndexer 未经检查的泛型转换：缩小 @SuppressWarnings 到私有辅助方法，加入 instanceof 类型检查。
- 注册密码强度校验：8-64 位 + 必须包含字母和数字，5 个测试覆盖边界。
- 移除 docker-compose.yml 中未使用的 mysql_data 和 redis_data named volumes。

### Compatibility

- 无数据库迁移；可在验证失败时回滚至 `v1.3.0`。

## [v1.3.0] - 2026-08-06

**Tag**：`v1.3.0`
**Commit**：`926177c9fb49804b48bf2aa65a956c4517359830`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-06T03:03:17Z`；应用节点 `2026-08-06T03:06:06Z`
**验收**：两节点 Socket active、完整 Compose 服务运行；SNI HTTPS 首页及最新/热门分页、文章与旧 ID 跳转、专栏、搜索、项目、Sitemap、RSS feed 和真实文章图片均为 `200`
**回滚基线**：`v1.1.0`

### Added

- 新增 `/feed.xml` RSS 2.0 最近文章 feed，供订阅器与搜索引擎发现最新内容。

### Fixed

- Sitemap 的 `lastmod` 仅反映真实文章更新；不再将未修改的静态页面标记为当天更新。
- 首页、文章列表和专栏页面依据相关已发布文章的实际最新更新时间生成 `lastmod`。

### Compatibility

- 无数据库迁移；可在验证失败时回滚至 `v1.1.0`。

## [v1.1.0] - 2026-08-04

**Tag**：`v1.1.0`
**Commit**：`13e72a885962bd6cd6c8a4f03f30982b408e5323`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-04T13:27:54Z`；应用节点 `2026-08-04T13:30:30Z`
**验收**：两节点 Socket active、完整 Compose 服务运行；SNI HTTPS 首页及最新/热门分页、文章与旧 ID 跳转、专栏、搜索、项目和真实文章图片均为 `200`
**回滚基线**：`v1.0.2`

### Fixed

- Markdown 安全清洗保留标题 `id`，恢复 Obsidian 标题锚点和页内链接跳转。

### Changed

- 发布规范明确：未特别说明时，每次生产部署默认升级 MINOR（小版本）。

### Compatibility

- 无数据库迁移；可在验证失败时回滚至 `v1.0.2`。

## [v1.0.2] - 2026-08-04

**Tag**：`v1.0.2`
**Commit**：`8452102ef1d4ca82204360fb221714e758793fc8`
**部署**：数据节点（`175.24.197.202`）与应用节点（`124.221.143.25`）均已部署并验收
**部署时间（UTC）**：数据节点 `2026-08-04T10:34:14Z`；应用节点 `2026-08-04T10:36:50Z`
**验收**：两节点 Socket active、应用与 Nginx 运行；HTTPS 首页、文章、专栏、搜索、项目与版本页均为 `200`，应用节点额外验证文章详情和真实图片为 `200`
**回滚基线**：无（`v1.0.1` 尚未记录完整验收结论）

### Changed

- 将前台“版本”调整为“关于”的二级入口，保留原版本更新地址。
- 发布流程改为受控脚本：自动验证工作区、Tag 与 Changelog，执行构建测试并清理 Maven Release Plugin 本机残留。

### Fixed

- 不再跟踪 Maven Release Plugin 生成的 `release.properties` 与 `*.releaseBackup`，避免残留文件污染下一次发布。

### Compatibility

- 无。

## [v1.0.1] - 2026-08-04

**Tag**：`v1.0.1`
**Commit**：`e9b1b177bac574db711bd22341870cdfa7a89fe6`
**部署**：待完成数据节点、应用节点验收
**回滚基线**：无（`v1.0.0` 启动失败，未完成验收）

### Fixed

- 修复 MeiliSearch 索引器存在测试构造器时 Spring 无法选择生产配置构造器的问题。

## [v1.0.0] - 2026-08-04

**Tag**：`v1.0.0`
**Commit**：`f40bda924df7b1d4de4a79146839197f76fda9ec`
**部署**：待完成数据节点、应用节点验收
**回滚基线**：无（首次正式发布）

### Added

- Markdown 技术博客：文章创建、编辑、发布、软删除、Slug 地址、目录锚点、GFM 表格、Mermaid、图片宽度保留与安全 HTML 清洗。
- 内容发现：文章列表、分类与标签筛选、全文搜索、热门/最新排序、统一分页与上一页/下一页导航。
- 专栏：前台专栏列表与详情、文章专栏导航；后台支持创建、绑定、移入移出、排序和删除专栏。
- 内容管理：文章、分类、标签、评论、项目展示与图片上传管理；标签支持删除，危险操作统一使用确认弹窗。
- Obsidian 同步工作流：图片上传、导入、更新、增量同步、内部链接修正和同步后校验。
- 账户与社区：注册、审批、禁用、个人主页、角色权限、登录、记住登录、登录后评论和文章评分。
- 阅读体验：响应式前台与后台、PWA、主题切换、阅读工具栏、阅读时长与进度统计、文章字数与编辑时间展示。
- 搜索与可发现性：MeiliSearch、SEO Meta/OG、Schema.org BlogPosting、Sitemap 与 robots.txt。
- 访问分析：访问日志、GeoIP 国家解析、统计看板、趋势与文章下钻分析。
- 运维与部署：受控运维监控、限流、Flyway 迁移、完整 Compose 部署、数据访问/外部服务双节点拓扑与 NFS 图片共享。
- 工程质量：DDD 分层和 ArchUnit 架构守护、变更覆盖率门禁、Java 21 构建约束与项目知识库。

### Security

- Spring Security 表单认证、CSRF 保护、细粒度 RBAC、内容所有权校验、上传内容校验、Markdown 清洗和受限宿主机部署 Socket。

### Compatibility

- 首次正式发布将包含既有 Flyway `V1` 至 `V18` 迁移；新环境从空库初始化，已有生产数据不得重写或回退已执行迁移。
- 旧的 `git pull main` 发布流程不再允许用于生产。

## 记录模板

```markdown
## [v1.2.3] - YYYY-MM-DD

**Tag**：`v1.2.3`  
**Commit**：`<40 位 SHA>`  
**部署**：数据节点、应用节点均已验收  
**回滚基线**：`v1.2.2`

### Changed

- 面向用户或运维的变更。

### Compatibility

- 数据库迁移、配置变更、回滚限制；没有则写“无”。
```

未创建新 Tag 的内容不得写入正式版本条目；已创建 Tag 但尚未部署或验收的条目必须标注“待验收”，不得宣称上线完成或作为回滚基线。
