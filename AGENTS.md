# D:\Flow — Agent 工程与防上下文爆载规范（Claude Code / Codex 最佳实践）

本仓库涉及大量高频看图、视频抽帧与多轮 Google Flow 生成迭代。为彻底杜绝 **Antigravity 长会话多媒体膨胀导致 `wsasend` 断连** 与 **多并发线程整点 OAuth 401 竞态失效**，所有在本目录工作的 Agent（Antigravity / Codex / Claude Code）必须遵守以下四层硬约束：

---

## 1. 媒体输入硬预算（向 Claude Code 图像 Token 预算学习）

1. **严禁在主对话直接 `read_file` 原始 `.mp4` 视频**：
   - 任何视频审查必须先用 `ffmpeg` / `flow_studio.media.ffmpeg_utils` 抽关键帧并拼成单张网格接触表再查看。
2. **看图必先“拼图 + 压缩”，禁止逐张直读多张 1 MB+ 原图**：
   - 单次迭代/对比验收必须由脚本合成为 **1 张紧凑 JPEG 对比图**（长边 `≤ 1280px`，`quality=85~86`，单张体积控制在 **`120–200 KB`** 以内，如 `D:\Flow\output\day2_repro_bench\run_repro.py` 的 `build_compact_comparison`）。
   - 严禁在同一主会话内连续 `read_file` 超过 **6 张未压缩 PNG 原图** 或累计读取超过 **`2.5 MB`** 媒体文件。
3. **主线程媒体计数硬警戒线**：
   - 单会话累计看图达到 **8–10 张紧凑对比图**（或累计媒体接近 ~2 MB）时，必须先将当前进度外化至磁盘状态文件，再提醒用户切新线程或执行 `/compact`，绝不在超重旧会话中硬撑。

---

## 2. 视觉审图子代理隔离（向 Claude Code Subagent 架构学习）

1. **高密度看图任务与主控编排线程物理隔离**：
   - 需要一次性审阅整集 10+ 镜关键帧、多轮 NG 对比或逐帧挑刺时，优先委派给一次性独立子代理（`invoke_subagent` / `delegate_task`）。
   - 子代理在**独立一次性上下文**中读取紧凑接触表/对比图，仅向主线程返回 **纯文本结构化诊断（JSON / 问题清单 / 改变量指令）**；主线程上下文保持 **0 额外图像负担**。
   - 对应剧组章程中「总导演 / 独立影评家 / 主演表演组」的独立审片职责，严禁把几十张中间试拍废图塞进主控线程。

---

## 3. 代码优先的量化预检 + 磁盘状态外化（向 Codex 工程范式学习）

1. **先跑代码算指标，再决定是否肉眼看图**：
   - 生成完关键帧/复现图后，先用 Python + PIL 自动校验：
     - **文件字节数与 SHA256 去重**（拦截重复旧图，避免无效看图）；
     - **区域色板 RGB 差值 / 亮度 / 纵横比校验**（快速定位色偏与构图偏移）。
2. **一切实验状态强制落盘（无状态可随时断电续跑）**：
   - 每次迭代自动落盘：`prompts/<tag>.txt`、`outputs/<tag>.png`、`comparisons/<tag>_vs_ref.jpg` 以及结构化 `manifest.json`（含 `project_url`、参考图路径、色差指标与时间戳）。
   - 即使会话因网络/401 中断，任何新线程只需读取 1 个 `manifest.json` 即可在 5 秒内无缝接力，彻底摆脱对超长对话记忆的依赖。

---

## 4. Antigravity / T3 Code 稳定性与 OAuth 401 避坑

1. **控制同账号并发活跃线程数（规避整点 401 竞态）**：
   - 同一 T3 Code 环境中，每个活跃 Antigravity 线程会启动独立 `acp-server` 进程并共享同一份 Google OAuth Keyring。整点 Token 刷新时，若同时有 3+ 条长跑线程并发刷新，容易触发 `UNAUTHENTICATED (code 401)`。
   - **最佳实践**：避免同时并行跑超过 2 条超长（>45 分钟）Antigravity 线程；长时间自动化批跑（如 10+ 镜关键帧/视频生成）应交由本地独立 Python CLI（`flow-studio run`）在后台执行，而不是让 LLM 对话长时间挂起轮询。
2. **本地代理大包稳定性（规避 `127.255.0.2:443 wsasend` 重置）**：
   - 保持上述媒体硬预算即可将单次 API POST 请求体稳定压在 **< 1–2 MB**（从根源消除代理大包 RST）。
   - 同时建议在本地代理规则中，将 `daily-cloudcode-pa.googleapis.com` 绑定到低抖动、支持长连接与大包上传的固定高速节点，避免自动负载切节点导致流式连接中途被 `forcibly closed`。
