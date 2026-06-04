# 科研的一整套skill
## 记录一：
### 日期：2026/05/30
### 参考设计
- 已有的github：https://github.com/Imbad0202/academic-research-skills-codex/blob/main/skills
### 碎片思路
- 审判家，要在调参设计，比如batchsize如果因为显卡内存OOM，就往下调，这个行为就该质疑啊？因为如果这个下调，那针对于我的大像素图像来说就很不稳定了。所以trainnee是需要审判的吗？

### Anthropic的agent teams orchestractor teams思路
#### Lead agent / Orchestrator

- 理解用户任务。
    判断任务是否值得拆。
    生成研究计划。
    选择 worker 数量，一般 3-5 个起步。
    给每个 worker 明确任务边界。
    收集结果后综合。
    判断是否还要追加研究。
- Worker / Subagent
    有自己的上下文窗口。
    只拿到原始任务、自己的子任务、可用工具、输出格式。
    自己搜索、读取、调用工具、压缩结果。
    不把完整过程塞回 lead，只返回高信号 findings。
- Task contract
    - 每个 worker 任务最好包含：
        - objective：要解决什么问题
        scope：只看哪些方向
        sources/tools：优先用哪些来源或工具
        exclusions：不要做什么
        output format：返回结构
        stopping condition：什么情况下算够了
        State / Memory / Checkpoint
- Anthropic 在 Research 系统里强调 lead 会保存 plan，因为长上下文可能被截断。复现时可以用：
    run_state.json
    tasks/{task_id}.json
    findings/{worker_id}.md
    trace.log
- Quality gates
    Anthropic 反复强调可观测性和验证。你需要记录：
        lead 拆了哪些任务
        每个 worker 查了什么
        工具调用是否失败
        哪些信息被引用
        final answer 依据哪些 worker findings

