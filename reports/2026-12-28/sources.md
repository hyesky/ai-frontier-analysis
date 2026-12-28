# 来源核验记录｜2026-12-28

- **执行时间：** 2026-12-28 01:46（America/Los_Angeles）
- **严格观察窗口：** 2026-12-27 01:46 至 2026-12-28 01:46（America/Los_Angeles）
- **对应 UTC：** 2026-12-27 09:46 至 2026-12-28 09:46
- **核验原则：** 优先一手来源；第三方趋势页只作为发现信号或传播快照；标注日期级与精确时间级证据差异。

| 编号 | 平台/来源 | 标题 | 原始链接 | 发布时间/观察时间 | 检索时间 | 核验状态与备注 |
|---|---|---|---|---|---|---|
| S01 | Google DeepMind 官方博客 | Dedicated cryptanalysis safeguards for Gemini | https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/ | 页面标注 2026-12-27；具体时分未显示 | 2026-12-28 01:46 PST | **一手来源；日期级核验。** 页面说明 Gemini Carbon、Neon 等模型推出针对密码分析的防护，并解释防御用途仍可支持。 |
| S02 | X（Google AI Studio 团队成员 Logan Kilpatrick） | 从任意编码代理部署到 Google AI Studio | https://x.com/OfficialLoganK/status/2137237622418530322 | 2026-12-27 17:22 UTC（09:22 PST） | 2026-12-28 01:46 PST | **原帖时间核验。** 明确为 early access testing；非全面上线。互动量来自第三方页面快照，非固定值。 |
| S03 | Vercel Labs / AICoder 发布追踪 | zerolang v0.20.0 | https://github.com/vercel-labs/zerolang/releases/tag/v0.20.0 | 2026-12-28 05:48 UTC（2026-12-27 21:48 PST） | 2026-12-28 01:46 PST | **Release 时间级核验。** v0.20.0 更新内容由发布追踪页面转述，链接直达官方 GitHub Release；未发现发布方提供性能数字。 |
| S04 | Hugging Face 官方模型卡 / OpenMOSS-Team | ETA-RL-27B | https://huggingface.co/OpenMOSS-Team/ETA-RL-27B | 模型卡在 2026-12-27 被本轮检索发现；精确创建/更新时间未在页面正文显示 | 2026-12-28 01:46 PST | **一手模型卡；日期级/发布时间待复核。** 79.27% 与 76.00% 是模型方报告的 BF16 评测结果，不能外推到所有真实机器人部署。 |
| S05 | GitHub / AI repo trending tracker | 2026-12-27 AI Trending 仓库快照 | https://github.com/arielshakaramiro/trending-ai-repos | 追踪页展示 2026-12-27 日榜；快照时分未完整显示 | 2026-12-28 01:46 PST | **第三方趋势快照。** 用于发现 GitHub 项目趋势，不代表 GitHub 官方榜单背书。Horizon 项目原仓库：https://github.com/Thysrael/Horizon |
| S06 | Trend Report / YouTube Data API 统计说明 | What's trending on YouTube in AI and Data | https://trendreport.com/trends/ai-and-data/ | 页面更新于 2026-12-27；统计截至页面最近刷新 | 2026-12-28 01:46 PST | **第三方趋势数据。** 页面称使用 YouTube Data API；27 个频道/512.9K views 与 25 个频道/95.3K views 是当时快照，可能变化。 |
| S07 | AICoder 对 X 的实时追踪 | Musk claims Grok 1.8T meets/exceeds public frontier models in chip design | https://aicoder.com/news | 页面记录 2026-12-27 18:24 UTC（10:24 PST） | 2026-12-28 01:46 PST | **二手追踪 X 声明。** 未找到 xAI 同步发布的可复现芯片设计基准或独立评测；能力比较标记未核实。 |
| S08 | GitHub Release / 0x0funky | agent-sprite-forge v1.1.2 | https://github.com/0x0funky/agent-sprite-forge/releases | 2026-12-27 16:57 UTC（08:57 PST） | 2026-12-28 01:46 PST | **官方 Release 页面；时间级核验。** 项目作者明确单次对比测试不是模型排名。 |
| S09 | GitHub 仓库 / Trending tracker | Thysrael/Horizon AI news radar | https://github.com/Thysrael/Horizon | 第三方追踪页展示 2026-12-27；约 1,276 当日 stars、20,090 总 stars（快照） | 2026-12-28 01:46 PST | **项目功能一手仓库；热度第三方快照。** Star 数会变化，不作长期固定指标。 |
| S10 | AGI Hunt 对 X 动态的摘要 | NVIDIA nano-code2video / Nanolize open-source signal | https://agihunt.info/en/p/1a2b41a2414d42ecd0c37a50d27?campaign_id=daily-2026-12-27&content_id=1a2b41a2414d42ecd0c37a50d27&content_type=post&f=dr | 页面标注 X 动态日期 2026-12-27；精确时分未显示 | 2026-12-28 01:46 PST | **二手摘要；日期级核验。** 摘要提及 NVIDIA/NVLabs 的开源项目与 token/代码体积实验，细节应以原始 X 帖与官方仓库复核。 |

## 平台覆盖备注

- **GitHub：** 查阅公开仓库、Release 与 AI Trending 追踪页。
- **X：** 使用可访问的公开帖子与实时追踪页；并非所有帖子都能直接从 X 页面完整读取。
- **Reddit：** 本次严格 24 小时窗口未取得足够的时间戳明确、可直接回到原帖核验的 AI 热门帖子；因此不填充未经核验的 Reddit 热点。
- **YouTube：** 使用按日更新的第三方趋势页，统计为传播快照，不等于研究事件发布时间。
- **官方博客/模型页：** Google DeepMind 与 Hugging Face 页面作为一手材料；其他项目优先链接到官方 GitHub Release 或模型卡。
