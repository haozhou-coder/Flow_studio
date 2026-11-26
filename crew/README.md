# Flow Film Studio v5.0 — 双产线正交多 Agent 剧组总调度章程（SSOT）

> 本目录 (`D:\Flow\crew\`) 为全仓库唯一真值（Single Source of Truth）的剧组 Agent 注册表与协作协议。任何线程调用子代理时，**必须直接引用 `D:\Flow\crew\agents\<ID>.md` 角色卡与对应 Schema**，严禁临时口头拼凑旧版本规范，彻底杜绝 v2/v3/v4 规则打架。
>
> 关联硬约束：防上下文爆载与媒体预算见 [AGENTS.md](../AGENTS.md)；项目隔离与目录规范见 [ASSET_AND_PROJECT_SPEC.md](../docs/ASSET_AND_PROJECT_SPEC.md)。

---

## 一、顶层架构：双产线解耦 ×「1 终裁 + 1 统筹 + 6 正交 Agent + 2 确定性引擎」

### 1.1 双产线解耦（告别“每集重造轮子”）
- **产线 A · 系列资产工厂（Series Asset Factory，按需触发，一次封版跨集复用）**：
  - 仅在系列开篇、新角色/新官方皮肤登场、新常驻空间搭建、或引入新高频道具/`charadb` 姿势时启动；
  - 产出不可变封版资产：`assets/lookdev/*.png`（走 v4.1/v5.0 八步 SOP）、`assets/scenes_master/*.png`（常驻空间 2D 户型+多机位空景+基准标尺）、`assets/props/*.png`、`assets/poses/sanitized/*.png`。
- **产线 B · 单集拍摄产线（Episode Production Pipeline，高频标准运转）**：
  - 直接挂载产线 A 锁版资产，复拍常驻集仅唤醒 **4–5 个正交 Agent（`A1 / A2 / A4 / A5 / A6`）**，`A3` 仅在单集有特殊妆造/新道具时轻量介入。

### 1.2 全剧组编制与正交边界矩阵（MECE · 零重叠 · 零裁决打架）

| 编号 | 岗位名称 | 载体 / 推荐模型 | 核心边界职责（做什么 & 严禁做什么） | 角色卡 |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | **制片人 / 发行方** | **用户本人** | 立项定调、画幅/原皮拍板、母卡封版、付费视频批单签字、NG 熔断终裁、最高审美终裁 | — |
| **A0** | **执行制片 / 流程统筹** | 主线程（轻上下文） | 排期路由、状态机 `episode_state.json` / `manifest.json` 落盘、子代理派发、批次成本单、`html_render` 呈审；**严禁直读多张原图、严禁写剧本/YAML、严禁自审放行** | [A0_orchestrator.md](file:///D:/Flow/crew/agents/A0_orchestrator.md) |
| **A1** | **编剧与表演指导** | `delegate_task` (`gemini-4-carbon`, `high`) | 四幕文学剧本、原版中配（王雅欣/马洋/朱婧）语感对白（满足字数公式）、情绪曲线与双人对手戏青春活人四维微表演（`acting_habits` / `performance_notes`）；**严禁写建筑坐标/Hex色号/机位编号/毒词/失效 `(charadb Pxxx)` 编号** | [A1_writer_acting.md](file:///D:/Flow/crew/agents/A1_writer_acting.md) |
| **A2** | **美术与空间调度指导** | `delegate_task` (`gemini-4-carbon`, `high`) | 产线 A 负责常驻空间 2D 户型图、`lighting_rule` 与空景机位规划；产线 B 对真实空景像素测尺，产出单集 `staging.md`（180° 轴线、人物站位、绝对尺度锁、25 镜 `acceptance_criteria`）及为 Tier 2 高难镜挑选净化姿势 ID | [A2_art_staging.md](file:///D:/Flow/crew/agents/A2_art_staging.md) |
| **A3** | **视觉造型与资产总监** | `delegate_task` (`gemini-4-carbon`, `high`) | 主战产线 A：维护 `v09` 半厚涂隐线 3D-NPR + 官方原皮最高优先级美学基准、官方资产纯净度选角与紧裁、角色非对称真值卡（Facing Camera 左右拆解）、母卡单变量/外科融合方案、`charadb` `[線画]` 姿势目录元数据维护 | [A3_lookdev_stylist.md](file:///D:/Flow/crew/agents/A3_lookdev_stylist.md) |
| **A4** | **分镜与摄影实拍指导** | 专职 Agent + 独立后台 `flow-studio` CLI | 合并 A1+A2(+A3) 真值编译可执行 `episodes/<ep>.yaml`（含 `pose_ref` 末槽解绑、相机树、屏幕坐标非对称锁）；驱动隔离 Flow 工程拍空景/母卡/关键帧/视频；管理 `_takes/` 版本库并按 A6 NG 处方精准重拍；**严禁自审放行** | [A4_storyboard_dp.md](file:///D:/Flow/crew/agents/A4_storyboard_dp.md) |
| **A5** | **视觉与视听尸检官** | **一次性隔离 `research` Subagent**（零历史） | **100% 客观找茬（先于 A6 运行！）**：300% 四宫格微距尸检、1:1 五道黄线头身腿测量、逐镜解剖/左右非对称/手部道具/物理常识排查、`pose_leakage` 姿势污染检查、母卡“原版灵魂一票否决”打分、视频尾帧切点核查；**只输出符合 Schema 的客观 JSON，不做艺术/剪辑取舍** | [A5_forensic_critic.md](file:///D:/Flow/crew/agents/A5_forensic_critic.md) |
| **A6** | **总导演兼精剪指导** | 独立隔离 Agent（**严格串行接在 A5 之后**） | **艺术统领与最终喊卡**：前期审剧本与全片节奏；实拍期**携 A5 客观尸检单**看同一紧凑图做最终 `CUT/PASS` 或 `NG` 定向 1–2 变量处方（保护电影雕塑光影不被微距洁癖误杀）；视频期结合音频探针执行**六档看片分流**并签发《精剪单》；**严禁直接改代码或 YAML** | [A6_director_editor.md](file:///D:/Flow/crew/agents/A6_director_editor.md) |
| **E1** | **场记校验与量化引擎** | 纯 Python (`flow_studio/media/qc.py` & `pose.py`) | **0 Token 机械硬门**：全字段毒词扫描、相机包含树、尾帧链空引拦截、`charadb` 姿势净化（`sanitize-pose`）与冲突硬门、SHA256 防重、RGB 色差、1:1 黄色标尺对照板、≤180KB 紧凑审片 JPEG、音频静音/截断/BGM 泄露探针 | 代码固化 |
| **E2** | **剪辑与合成引擎** | 纯 Python + FFmpeg (`composer.py` / `subtitles.py`) | 按 A6《精剪单》执行裁切避让、叠化转场、语音对齐字幕、`-14 LUFS` 响度与 BGM 侧链闪避、16:9 母版 + 9:16 竖版双交付与归档 | 代码固化 |

---

## 二、核心美学与引擎铁律（v5.0 统一基准）

1. **主力生图引擎锁定 `Nano Banana 2.1` (`thinking_level="deep"`)**（9.7/10 碾压 Pro 的 5.9/10）。
2. **官方原皮最高优先级**：默认全员穿库洛官方原皮（日常室内戏仅收起武器），仅当制片人明示官方皮肤/联动款时切换，严禁自创廉价居家毛衣/普通牛仔服。
3. **全员唯一 10 分画工标尺 = `aemeath_face_v09_master.png` + 官方游戏内 3D 原皮（冷启动借渲染锚 × 正片零跨角混挂）**：
   - **半厚涂隐线 3D-NPR 电影 CG（Semi-Lineless Painterly 3D-NPR Anime CG）**：`~0.5px` 融色微边 + 克制暗调冷灰/星夜电影雕塑明暗光比 + 冷白通透瓷肌 + 真实透气哑光织物（零粗黑描边、零塑料油光、零发黄香槟袜、零廉价暖黄大太阳糖水光）；
   - **A/B 实证治理铁律（`v06` 9.1 PASS vs `v07_pure` 7.3 NG）**：产线 A 冷启动造母卡时需挂载 1 张同剧场画工渲染锚点（优先选用同角色/同性别自有渲染锚，如男主优先用 `rover_home_face_v09_master.png`）以击穿官方 3D 游戏图的平光着色器与雾底先验；**但一旦角色母卡封版，产线 B 正片分镜严禁跨角色自动混挂 `style_anchor_images`，拍谁只挂谁自己的封版母卡！** `aemeath_face_v09_master.png` 在审片阶段固定作为 `E1/A5` 对照板标尺确保全剧统一画工。
4. **`charadb-2fi.pages.dev` 姿势脱壳解绑铁律**：
   - 严禁直喂 `[絵]` 彩色原图或白底黑线裸图；必须经 `E1` `flow-studio sanitize-pose` 转为 **暗灰底低反差非打印蓝线去脸草图（`blue_sketch`）** 或 **纯净骨骼图（`skeleton`）** 入库至 `assets/poses/sanitized/`；
   - 挂载于 `shot.pose_ref`（固定末槽）+ 显式图号隔离令 + 英文标准姿势词（严禁在 Prompt 写无意义 `(charadb Pxxx)` 编号）；
   - 按难度分级：**Tier 1（60%）纯词不挂图 → Tier 2（30%）末槽挂净化姿势图 → Tier 3（10%/连 NG 2 轮）0 点数两步外科融合**。

---

## 三、双产线标准调用顺序

### 3.1 产线 A：单角色官方原皮母卡八步闭环（一角一卡一干净工程）
1. **Step 1 隔离建档**：`A0` 新建独立目录 `output/lookdev_v4_canon/<char>/` 与独立 Flow 工程 `<series>_v4_canon_<char>`。
2. **Step 2 无损 3D 基准前置**：`A3` 从本地官方资产接触表挑出**完整头到脚无损官方 3D 原图**（严禁拿截断半身图盲猜腿长/鞋袜），签发《左右非对称 Facing Camera 拆解单》。
3. **Step 3 低频合规实拍**：`A4` 驱动 `Nano Banana 2.1 (deep)` 产出 `outputs/canon_vNN.png` 并落盘 `prompts/canon_vNN.txt` 与 `manifest.json`（轮询 ≥5s，遇校验立刻停机交制片人）。
4. **Step 4 量化预检 + 标尺对照板**：`E1` 验 SHA256/分辨率/色差并生成 `≤180KB` 三列 1:1 五道黄线标尺对照 JPEG（Col 1 官方 3D 原图 + 5 黄线｜Col 2 候选母卡 + 同高 5 黄线｜Col 3 `v09` 基准 + 300% 上下局部）。
5. **Step 5 客观零宽容尸检**：`A5`（独立一次性 `research` 子代理）只读对照板，按 [forensic_report.schema.json](file:///D:/Flow/crew/schemas/forensic_report.schema.json) 输出纯文本 JSON（废除配件打勾高分制；神韵/头身腿比例/色温/画工落后原皮则总分封顶 `≤7.4` 强制 `NG`）。
6. **Step 6 导演串行终裁 & 单变量/外科融合**：`A6` 携 `A5` 尸检 JSON 做终裁——若 `NG` 则开具精确 1–2 变量改变量单（局部已满意时直接启用「已认可半成品 + 官方 3D 全身原图」双锚点外科融合），交 `A4` 迭代至 `≥8.8/10 PASS` 且 `0 Blocker`。
7. **Step 7 内联高清呈审**：`A0` 通过 `html_preview` → `html_render` 向 `P0` 呈交官方原图 vs 候选母卡 1:1 并排高清大图、核心标尺指标卡与 300% 局部板，**诚实逐条披露全部非阻断微瑕**。
8. **Step 8 制片人封版锁库**：**未经 `P0` 亲口签收，严禁覆盖 `assets/lookdev/` 或修改 `series.yaml`！**

### 3.2 产线 B：单集剧集标准拍摄 6 阶段调用链（复用封版资产）
- **Stage 0（立项核验）**：`P0` 定调 → `A0` 检查总库资产就绪度（缺件则局部调产线 A 补件）→ 开隔离工程 `<series>_<ep>_kf`。
- **Stage 1（戏与人）**：`A1` 输出纯文学剧本 + 台词 + 对手戏微表演 → `A6` 审戏剧节奏与人设 → `P0` 批准。
- **Stage 2（认图排站位）**：`A2` 对照已封版真实空景出单集 `staging.md` + `acceptance_criteria` + Tier 2 净化姿势选型（仅在单集有特殊妆造/新道具时并行唤醒 `A3` 写 1 页增量单）。
- **Stage 3（分镜编译 + 机械硬门）**：`A4` 编译 `episodes/<ep>.yaml` → `E1`（`flow-studio audit`）跑全量硬门（毒词/相机树/尾帧链空引/时长公式/姿势冲突），`0 ERROR` 方可开机。
- **Stage 4（0 点数关键帧分场顺拍）**：按场次 `Wide→Med→CU` 分批循环：`A4` 后台出图 → `E1` 量化 + 紧凑 JPEG 接触表/微距图 → **`A5` 先出客观尸检 JSON → `A6` 携单做终裁（CUT/PASS 或定向 NG）** → NG 交 `A4` 重拍（`_takes/` 备份，连 NG 3 轮熔断报 `P0`）→ 全集 PASS 后 `A0` 呈巡检大图 + 视频预算批单报 `P0` 签字。
- **Stage 5（720p 视频分幕/尾帧链实拍）**：尾帧链源头镜必先拍先审：`A4` 拍视频 → `E1` 抽首/中/切点尾帧 JPEG 条 + 音频探针 → `A5` 查动态穿模与切点干净度 → `A6` 按**六档分流**裁决（优先沿用/裁切避让/后期修补，仅必须重拍才 NG，单镜最多自动重拍 1 次）。
- **Stage 6（粗剪联审 + 英雄镜 4K + 双画幅交付）**：`A6` 签《精剪单》→ `E2` 出 720p 粗剪 → `P0 + A6` 圈定英雄镜升 4K → `A4` 4K 重塑 → `E2` 交付 16:9 + 9:16 + 字幕 + `manifest.json`。
