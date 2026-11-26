# Google Flow 项目隔离策略与分集素材归档规范

本文档结合 `flow_studio` 在《鸣潮·爱弥斯》120s 漫剧实测中的稳定性数据，正式确立面向**竖版短视频平台（抖音 / TikTok，120s～180s）**与**横版长视频平台（YouTube / 哔哩哔哩，300s～420s）**的工程级项目管理与分集素材归档架构。

---

## 一、核心架构结论：**「一个视频（或单幕）= 一个独立 Flow 项目」+「本地剧集共享资产总库」**

切忌「整部剧本/多集共用一个 Google Flow 项目」。在 `day03_120s` 实测中，复用旧项目画布超过约 **55+ 张媒体卡片** 后，Google Flow 网页端会出现明显的云端同步瓶颈（报错「未能保存部分工作内容，请刷新并重试」、卡片长期卡在 `99%`、重名自动标题导致资产选择器误挂载）。新建按集隔离的独立 Flow 项目后，出图稳定性与匹配准确率立刻恢复 100%。

### 1.1 两类内容线的 Flow 项目拆分标准

| 内容线 | 目标平台 | 成片时长 | 典型镜头数 | Flow 项目粒度 | 成片画幅交付 |
|---|---|---|---|---|---|
| **主线：竖版短视频** | 抖音、TikTok、小红书、Reels | `120s ~ 180s` | `24 ~ 36 镜` | **1 集（1 个视频）= 1 个独立 Flow 项目**<br>（若重绘后画布卡片 > 45 张，在视频阶段前用 `--new-project` 开新画布专拍视频） | 保留 **16:9 电影母版** + 自动派生 **9:16 竖版成片**（支持「电影居中+微虚化氛围底+大号安全区字幕」或「9:16 原生构图」） |
| **支线：横版长视频** | YouTube、哔哩哔哩 | `300s ~ 420s` | `60 ~ 90 镜` | **1 幕 / 每 25 镜 = 1 个独立 Flow 项目**<br>（例如 `ep01_act1`、`ep01_act2`、`ep01_act3` 各自独立项目，本地由同一剧本总控剪辑拼合） | **16:9 1080p / 4K 电影母版**（2.05:1 银幕遮幅 + 双语/中文 ASS 字幕） |

### 1.2 为什么本地共享总库 + 云端分集隔离是最优解

1. **云端轻量防崩**：每个 Flow 项目只承载当前集/当前幕所需的 `<= 45` 张卡片，避免触发 Flow 网页端状态持久化上限。
2. **角色与场景零漂移**：角色立绘、官方 3D 面部特写、多机位无人空景母版全部沉淀在本地剧集仓库中；`flow_studio` 通过**内容哈希短名上传（`<前缀18位>_<4位MD5>.png`）**自动按需同步到新 Flow 项目，既绝不重名碰撞，又能在重绘后 100% 命中最新文件字节。
3. **重绘与多版本可追溯**：任何分集执行 `--new-project` 切换干净画布后，`output/<episode_id>/run_state.json` 会自动记录该集最新的 `flow_project_url` 并支持断点续跑。

### 1.3 Google Flow 项目强制命名规范（由 `flow_studio` 自动重命名执行）

严禁保留 Google Flow 默认的 `11月 25 - 04:13` 时间戳名称！`flow_studio` 在新建或进入任意分集 Flow 项目时，**自动执行规范重命名**，确保在 Flow 首页一眼按系列、分集、阶段精准检索与归档隔离：

- **标准命名格式**：`<系列简称>_<分集ID>_<阶段标识>`（短小清晰、无特殊字符、按字典序天然归类）
  - 单角色官方原皮母卡精修画布：`<series>_v4_canon_<char>`（例如：**`wuwa_v4_canon_aemeath`**、**`wuwa_v4_canon_lynae`**，一角一卡独立隔离，杜绝跨角色串图）
  - 关键帧 / 空景精修画布：`<series>_<episode_id>_kf`（例如：**`wuwa_day03_120s_kf`**）
  - 720p / 4K 视频实拍画布：`<series>_<episode_id>_vid`（例如：**`wuwa_day03_120s_vid`**）
  - 长视频按幕拆分画布：`<series>_<episode_id>_act1_vid`、`..._act2_vid`
- **落地机制**：`flow_driver.py` 的 `rename_current_project()` 直接操作 Flow 顶部栏 `flow-navigation-header input` 完成自动更名并回车落盘；旧的纯时间戳测试项目可在交付后直接归档或删除。

---

## 二、标准本地目录与分门别类归档规范

### 2.1 剧集共享总库（跨分集复用，只增不乱）

```text
templates/<series_id>/
├── series.yaml                    # 全剧视觉圣经、角色非对称锁定、固定机位空景定义、默认参数
├── lore_bible.md                  # 世界观、人物关系、官方中配声线锚点
├── crew_protocol.md               # 导演 / 编剧 / 摄影组四阶段协作与质检红线
├── assets/
│   ├── ingame_3d/                 # 无损官方游戏内 3D 头到脚全身基准图与三视图（母卡比例硬标尺）
│   ├── lookdev/                   # 仅存放经制片人亲口签收锁版的剧场级定妆母卡（未签收严禁覆盖）
│   ├── official/                  # 官方定妆基准图（角色 3D 面部、立绘等，严禁混入测试废图）
│   │   ├── aemeath_*.png
│   │   ├── rover_*.png
│   │   └── lynae_*.png
│   ├── scenes_master/             # 跨集复用的定版无人空景母版（如公寓玄关 4 机位、餐厅 4 机位）
│   ├── props/                     # 跨集高频关键道具定妆图（如万能银色门卡等）
│   └── audio/                     # 剧集通用配乐与音效（bgm_daily_sweet.mp3 等）
└── episodes/
    ├── day03_120s_director_plan.md  # 导演总控与轴线图
    ├── day03_120s_script.md         # 编剧终审签发剧本
    └── day03_120s.yaml              # 摄影组编译的可执行防穿帮分镜 YAML
```

### 2.2 单集产物隔离归档（一集一目录，阶段清晰可复查）

```text
output/<episode_id>/
├── run_state.json                 # 本集绑定的独立 Flow 项目 URL、每镜状态与提示词快照
├── plates/                        # Stage 0：0 点数无人空景底图（<ep>_p01.png ~ p08.png）
├── keyframes/                     # Stage A：定版 0 点数关键帧（<ep>_s01_s.png ~ s25_s.png）
├── raw_videos/                    # Stage B：720p 定剪与精选 4K 重塑原始镜头（s01.mp4 ~ s25.mp4）
├── qc/                            # 审片资产：关键帧 Contact Sheet、视频切点抽帧条、导演审计报告
│   ├── <episode_id>_keyframes_qc_p01.png
│   ├── <episode_id>_videos_qc_p01.png
│   └── director_keyframe_review.md
├── post/                          # Stage C：裁切对齐单镜、拼接母带与字幕源码（ASS / SRT）
│   ├── prepared_clips/
│   ├── concat_base.mp4
│   ├── subtitles.ass
│   └── subtitles.srt
├── deliverables/                  # 最终面向平台发布的干净交付包
│   ├── <episode_id>_16x9_master.mp4      # 1080p 16:9 电影母版（YouTube / B站 / 归档）
│   ├── <episode_id>_9x16_vertical.mp4    # 1080x1920 9:16 竖版成片（抖音 / TikTok 首发）
│   ├── <episode_id>_subtitles.srt        # 可选外挂字幕
│   └── manifest.json                     # 本集镜头清单、Flow 项目链接、点数账单与校验哈希
└── debug/                         # 异常排查截图（交付归档时可安全清空）
```

---

## 三、推荐全流程开机守则（零废片、控点数）

1. **先 0 点数图、后付费视频**：必须先完成 `plates` + `keyframes` 全部出图，生成 `qc/` 巡检大图并经导演复核与发行方拍板后，再启动 `--stage videos`。
2. **图/视频分项目隔离阈值**：当一集经过多轮 0 点数精修导致当前 Flow 项目卡片总数接近 **40 张** 时，进入 `--stage videos` 前直接加 `--new-project` 开一个全新干净 Flow 项目专拍 25 条视频（本地已定版的关键帧会自动按内容哈希短名上传，零影响且最稳）。
3. **720p 先定剪、4K 只升英雄镜**：全片先用 `720p` (`x1`) 拍完剪出初版审片，确认台词口型、动作衔接与剪辑节奏无误后，仅对特写/高光镜头执行 4K 高清重塑并重新 `compose`，整体点数节省 50%+。
