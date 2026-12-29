# 6500 名员工、数百万次工具调用：WEX 为什么要给 MCP 网关加上“人的身份”

*Agent 能替员工打开 Jira、查 GitHub、搜日志，但企业不能只知道“调用成功”，还必须知道是谁授权它做的。*

![WEX 身份感知 MCP](images/cover.svg)

如果一个 AI Agent 替你打开 Jira、搜索共享盘，再去 Splunk 查一段日志，安全团队最先问的通常不是它答得准不准，而是：这次操作到底算谁做的？

用一个共享服务账号，答案往往很模糊。所有人和所有 Agent 都从同一个入口进去，日志里只留下一个系统身份。出了问题，管理员知道工具被调用，却未必知道是谁让它调用、它继承了谁的权限。

AWS 12 月 28 日发布的 WEX 案例，试图解决这个身份归属问题。WEX 是支付与企业服务公司，近 6500 名员工以及越来越多的 Agent，通过一个共享的 MCP 服务访问企业系统。这个网关建立在 Amazon Bedrock AgentCore 上，连接的系统包括 Atlassian、GitHub、Google Workspace、Splunk、Grafana、Workday、Snowflake 等。

案例里有几个数字值得注意。AWS 与 WEX 称，生产网关自 2026 年 5 月开始运行；截至 12 月 1 日的 90 天内，处理约 1420 万次 MCP 请求，其中约 99.4 万次是工具调用。更关键的是，用户委托的操作会关联到具体员工身份，并沿用该员工在目标系统中的权限，而不是所有 Agent 都拿着一把万能钥匙。

这才是“身份感知”真正有价值的地方。MCP 负责让模型连接工具，但协议本身不会自动解决权限治理。谁能调用哪个工具、代表谁调用、授权什么时候失效、日志能否追溯，仍然需要身份系统和企业策略来兜底。

WEX 的实践说明，Agent 进入企业后，工具接入不应再靠每个团队各自保存一份长期凭证。更稳妥的方向是统一入口、按人委托、按任务授权，并把每一次动作记到可以追责的身份上。

**配图说明：** 本图为按本文主题单独设计的原创编辑插画，不是现场照片或产品截图。

**延伸阅读**
- [主要来源](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/)

---

*「AI前沿分析」独立文章｜发布日期：2026-12-28｜观察时区：America/Los_Angeles*