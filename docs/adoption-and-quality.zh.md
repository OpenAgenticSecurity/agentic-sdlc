# 采用路径与质量维度

**状态：** 使用者指导，不是新增的强制执行标准。**English:** [adoption-and-quality.md](adoption-and-quality.md)。

## 1. 从实际风险出发，而不是迁移框架

当 Coding Agent 修改仓库，而你需要检查完成声明、测试覆盖和合并边界时，使用 `agentic-sdlc`。不需要替换 Agent、模型或现有 CI。先采用最小必要能力：

| 需求 | 入口 | 证据实际说明什么 |
|---|---|---|
| 了解仓库缺口 | `python3 scripts/audit-repo.py /path/to/repo --format json` | 对已检查文件的候选静态发现；必须检查 `derived_status` |
| 给 Agent 提供约束 | 按需安装 `skills/` | Agent 阅读的指导，不是独立强制策略 |
| 建立仓库级护栏 | `scripts/bootstrap.sh --profile L0 --target /path/to/repo --dry-run` | 预览配置，不修改目标 |
| 引入团队 CI | 使用真实技术栈、测试命令初始化 L1 | 针对精确修订版本的候选检查 |
| 保护合并边界 | 配置外部 Branch Protection / Rulesets、Status Source 和独立审查 | 需要独立确认服务端真实生效 |

不能把进程退出码为零解释成“所有代码均已检查且没有漏洞”：还要检查 `derived_status` 和覆盖范围。若明确要求完整静态覆盖，请运行 `python3 scripts/audit-repo.py /path/to/repo --require-complete-scan`，或为 Composite Action 设置 `require-complete-scan: 'true'`。这样不改变默认咨询模式，却可以拒绝覆盖不完整的检查。`PASS` 只针对被执行的规则与观察，不代表软件已经得到完整安全证明。

## 2. 黄金路径：从任务到独立审查的变更

1. **绑定事实。** 记录任务、目标仓库、Base/Head 修订、受影响组件和真实测试；不要长期依赖浮动 `main` 指令。
2. **产生候选结果。** Coding Agent 在独立分支或 Worktree 中工作，遇到对应风险时使用 `secure-vibe-coding`。
3. **检查实现。** 运行产品真正的 Build、Lint、Type Check、Tests，同时执行仓库审计和 PR Diff 检查。
4. **验证完成声明。** 记录精确 Head SHA、命令、结果、未执行项及 `does_not_prove`；模型自述执行过测试不等于证据。
5. **保护合并边界。** 配置服务端必需检查和独立 Review。本地 Hook 和候选 CI 不能自证权威。
6. **发布后观察。** 将验证过的故障转化成负向回归测试和聚焦的规范更新。

采用成功的标准是：首次使用者能复现一次被拒绝的负向测试、定位证据，并解释哪些行为仍不在控制范围内。

## 3. 可选的产品体验质量通道

软件功能安全与用户体验质量是不同的验收维度。UI 变更可在产品自己的 CI 或人工 Review 中增加**独立**的 Design/Experience 通道：

- **确定性信号：** 有无真实截图、布局溢出、图片替代文本、部分无障碍检查、交互状态覆盖和回归测试。
- **主观信号：** 任务清晰度、视觉层级、可用性与审美；比较必须注明场景与评价者。
- **证据：** 观察 URL、视口、状态、截图摘要、工具版本、准确修订和限制。
- **裁决：** 未观察到的结果必须是 `NOT_RUN` 或 `UNKNOWN`，不能是 `PASS`；高审美评分不能抵消关键功能或安全失败。

可由独立项目实现这条通道；共享证据约定不意味着它成为 SDLC 安全保证。不能把私有或第三方设计工具的安装变成这个公开仓库的接入前置条件。

## 4. 相邻的 Runtime 领域

若被交付的软件本身是 Agent Runtime，可通过 [production-agent-patterns](https://github.com/OpenAgenticSecurity/production-agent-patterns) 寻找故障 DEF、加固 PAT 和核验 CHK。Runtime 的实际行为必须在目标环境独立验证；本仓库则负责该修复如何开发、审查和交付。

两个仓库的 L1/L2 分级含义不同，不应合并成一个不加说明的评分。应分别报告 Delivery Assurance 与 Runtime Assurance。

## 5. 有意义的 Assurance 声明

有意义的报告必须回答：**声称了什么、绑定哪个精确修订和环境、在谁的授权下、由谁独立观察、排除了哪些情况？**

至少应区分 `PASS`、`FAIL`、`NOT_RUN`、`UNKNOWN` 与 `WAIVED`；不能把未知或跳过归入成功。本页仅为采用指导，不是新的跨仓库正式 Schema，也不建立可信的 Receipt 服务。

## 6. 本指南不证明什么

安装 Skills 不强制 Agent 遵守。候选检查通过不证明服务器启用了分支保护。截图不证明 UI 可用。本地 Hash 只证明文件字节一致，不证明独立来源与生产事实。Fixture 测试通过不证明生产系统的 Assurance 水平。
