# 代码格式化规范

## 目标

格式化是 AI Agent、开发者和本地质量检查之间的确定性收尾步骤。格式化器只调整代码外观，不承担语义级 lint；GitHub Actions 不执行项目质量门禁，也不替代本地格式化流程。

## 工具与规则

| 文件                                                                 | 工具                            | 规则                                                            |
| -------------------------------------------------------------------- | ------------------------------- | --------------------------------------------------------------- |
| Java                                                                 | Spotless + palantir-java-format | 根 `pom.xml` 统一配置；4 空格缩进、120 列目标行宽               |
| JavaScript（含 mjs/cjs）/TypeScript/HTML/CSS/SCSS/JSON/YAML/Markdown | Prettier                        | `.prettierrc.json`，目标行宽 120；Markdown `proseWrap=preserve` |
| Shell                                                                | shfmt 3.11.0                    | 2 空格缩进、case 缩进、语法感知换行                             |
| 通用文本                                                             | `.editorconfig`                 | UTF-8、LF、文件末尾换行、行尾空格和基础缩进                     |

Markdown 的 Mermaid、Obsidian 特殊语法必须先通过 fixture 验证；锁文件、生成物、依赖目录、压缩文件和二进制文件不纳入格式化。移动端 `apps/mobile/.expo/`、`android/` 和 `ios/` 是生成目录，必须同时从全树扫描与显式路径收集中排除；质量检查重复执行不得因上一次生成的 public config 失败，插件与测试源码仍要检查。

带 Thymeleaf 等服务端模板语法的 HTML（`**/src/main/resources/templates/**/*.html`）显式保护，不交给纯 HTML formatter 解析；这类模板必须由对应模板工具或人工维护。

## 命令

格式化实现由模板管理的 `tools.project_format.formatting` 维护，`tools.bytedepth.formatting` 保留项目告警策略适配；两个 Shell 路径仅作为兼容入口。忽略规则统一读取 `.prettierignore`，全量扫描与显式路径使用同一规则；不跟随符号链接。Copier 答案文件由 Copier 生成并维护，排除格式化，避免改写更新基线。工程回归使用 `python3 -m unittest discover -s tests/engineering -p test_formatting.py`，覆盖坏输入、只读检查和幂等。

统一入口不依赖 Git，按路径工作：

```bash
bash scripts/format-code.sh path/to/file path/to/directory
bash scripts/format-check.sh path/to/file path/to/directory
bash scripts/format-code.sh --all
bash scripts/format-check.sh --all
```

`--changed` 是可选的 Git 读取适配器；格式化脚本永远不会执行 `git add`、`git commit` 或其他 Git 写操作。无参数调用直接失败并显示帮助。

Prettier 依赖项目本地 `node_modules`。依赖安装完成后再运行格式化和测试，不得与使用 `node_modules` 的检查并行；本地质量入口的执行顺序由 `test_quality.py` 校验。先执行：

```bash
npm ci --ignore-scripts --no-audit --no-fund
```

shfmt 使用固定版本并校验 SHA-256，二进制缓存位于用户或 release-platform 构建缓存目录，不提交到仓库。缺少 Node/Maven 依赖时 formatter 直接失败，不隐式安装依赖。

Java 也可以直接通过 Maven Wrapper 调用 Spotless：

```bash
# 已配置的 JAVA_HOME 必须为 Java 25。
./mvnw com.diffplug.spotless:spotless-maven-plugin:3.10.2:check
```

Java 的唯一格式化实现是根 `pom.xml` 中固定版本的 Palantir Java Format。它采用 4 空格缩进和 120 列布局，并针对 lambda 与链式调用做了更适合代码审查的换行。IntelliJ IDEA 必须安装同版本的 `palantir-java-format` 插件并启用它，`⌘⌥L` / `Ctrl+Alt+L` 才会与 Spotless 使用同一套格式化算法；IDEA 自带 Java Formatter 不作为仓库格式化器。

IntelliJ 设置路径：`Settings/Preferences → Other Settings → Palantir Java Format → Enable palantir-java-format`。插件版本必须与 `palantir-java-format.version` 一致；插件不可用时，使用仓库脚本或 Maven Wrapper，不要使用 IDEA 内置 Java formatter 生成提交内容。

`.editorconfig` 中的 Java 规则只提供 IDE 基础缩进和右边界提示，不能改变 Palantir formatter 的换行算法，也不能替代 IntelliJ 插件。

## AI Agent 收尾流程

```text
修改代码
→ format-code（默认按明确路径）
→ format-check
→ run-local-quality.sh（最先再次执行全仓库 format-check）
→ 测试
→ 检查 git diff
→ 提交 PR
```

首次全仓库格式化、formatter 升级和业务修改必须分开提交。格式化工具的 fixture 测试必须保持幂等：连续执行两次格式化不得产生第二次变化。

格式化必须在提交 PR 前由 AI Agent 或开发者本地完成；仓库不再维护 GitHub Actions quality workflow。release-platform 的 QUALITY/BUILD 由 Host Agent 按候选 SHA 执行，不承担本地 formatter 的替代职责。

## 复用

当前实现先服务 Maven 多模块项目。稳定后再抽取为独立版本化模板仓库；其他项目保留自己的工具版本、忽略规则和锁文件，不使用 Git submodule。Gradle 适配器不在当前范围内。

显式路径也必须检查项目内的父目录软链接，并按真实目标应用生成目录排除规则；不能通过别名把 Android/iOS 或外部目录带入扫描。macOS `/var` 等位于项目根以上的系统别名不影响正常路径。对应反例由 `test_formatting.py` 验证。
