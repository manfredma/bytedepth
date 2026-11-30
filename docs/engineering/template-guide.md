# 工程模板

bytedepth 使用 domain、app、infrastructure、adapter 和 start 五层模块。
模板中的架构测试检查模块依赖方向。

## 更新

项目通过 `.copier-answers.yml` 记录模板来源、版本和参数。
在干净的 Git worktree 中指定目标版本执行 `python3 -m tools.project_format update --vcs-ref <版本>`，
该命令先验证 Git 支持 Copier 的 diff 参数，再更新并检查冲突；预检失败时通过 PATH 选择已安装的兼容 Git。审查差异、解决冲突并清理 `.rej` 文件后执行 `bash scripts/run-local-quality.sh`。

保留项目专属配置和测试，更新模板后核对质量检查仍覆盖这些内容。

质量入口使用 PMD 检查 Java，按 Git 基线识别变更类，并检查这些类的行、分支和方法覆盖率。
默认基线为最近的 Git 标签，也可通过 `COVERAGE_BASE_REF` 指定已验证的基线提交。缺失基线或覆盖率执行数据时检查失败。
