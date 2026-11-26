# Flow Film Studio v5.0 — 剧组协作章程（《鸣潮·星炬学院》系列绑定页）

> **单一真值声明（SSOT）**：全仓库剧组编制、双产线路由、单集 6 阶段调用链、v4.1/v5.0 候选母卡八步 SOP、`charadb` 姿势脱壳解绑铁律以及 `A0 ~ A6` 角色指令卡已正式统一迁移并工程化至 **[D:\Flow\crew\README.md](file:///D:/Flow/crew/README.md)**。本文件仅维护本系列（`wuwa_aemeath_7days`）的专属角色进度锁表与系列级毒词速查，绝不再与总章重复分叉！

---

## 一、本系列核心引用索引
- **剧组总章（SSOT）**：[crew/README.md](file:///D:/Flow/crew/README.md)
- **角色卡片**：
  - [A0 执行制片/统筹](file:///D:/Flow/crew/agents/A0_orchestrator.md) ｜ [A1 编剧与表演指导](file:///D:/Flow/crew/agents/A1_writer_acting.md) ｜ [A2 美术与空间调度](file:///D:/Flow/crew/agents/A2_art_staging.md) ｜ [A3 视觉造型与资产总监](file:///D:/Flow/crew/agents/A3_lookdev_stylist.md)
  - [A4 分镜与摄影实拍](file:///D:/Flow/crew/agents/A4_storyboard_dp.md) ｜ [A5 视觉与视听尸检官](file:///D:/Flow/crew/agents/A5_forensic_critic.md) ｜ [A6 总导演兼精剪指导](file:///D:/Flow/crew/agents/A6_director_editor.md)
- **结构化交接 Schema**：[forensic_report.schema.json](file:///D:/Flow/crew/schemas/forensic_report.schema.json) ｜ [episode_state.schema.json](file:///D:/Flow/crew/schemas/episode_state.schema.json)
- **系列设定与防爆载规范**：[lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md) ｜ [AGENTS.md](file:///D:/Flow/AGENTS.md) ｜ [ASSET_AND_PROJECT_SPEC.md](file:///D:/Flow/docs/ASSET_AND_PROJECT_SPEC.md)

---

## 二、本系列全量跨模态毒词黑名单（已 100% 同步固化进 `E1` `flow_studio/media/qc.py`）

| 毒词分类 | 禁用毒词（`flow-studio audit` 全字段自动拦截） | 经过验证的安全替代写法 |
| :--- | :--- | :--- |
| **画风粗糙毒词** | `2D anime`, `cel-shaded`, `Kyoto Animation`, `sakuga`, `anime lineart`, `thick black outline` | `semi-lineless painterly 3D-NPR anime CG`, `hair-thin (~0.5px) dissolving colored edges` |
| **过载发塑毒词** | `hyper-sharp yarn fuzz`, `glossy plastic`, `over-rendered UE5 pores` | `refined breathable matte woven fabrics`, `luminous cool translucent porcelain skin` |
| **少女老气御姐毒词** | `heavy-lidded`, `narrowed vertically`, `smug`, `scheming`, `sly fox`, `cat-like smirk`, `seductive` | `fresh 17-18yo proportions (short mid-face, petite nose, softly tapered V-chin)`, `bright spirited teasing gaze` |
| **误导闭眼毒词** | `smiling crescent`, `squinted smile`, `wink`（要求睁眼镜时） | `BOTH eyes open and gleaming` |
| **纹理/粉象毒词** | `lace-like`, `patterned highlight`, `halo`（非角色专属头环语境） | `crisp intersecting angled multi-strand cast shadows`, `clean silky hair ribbons` |
| **冷白织物发黄油光毒词** | `champagne-white`, `silk-satin`, `warm-ivory` | `pure cool snow-white soft matte-opaque fabric (#F4F7FC) with cool lavender-grey shading` |
| **反向粉象交叉腿毒词** | `ZERO X-crossing`, `steps forward` | `both legs standing openly separated side-by-side with a continuous clean vertical dark background gap` |
| **少男显老骨相毒词** | `cheek hollow`, `chiseled jaw`, `sculpted jawline`, `neck tendons`, `broad masculine shoulders` | `sleek 18yo Kuro bishounen proportions (clean narrow jawline, ~2.0x head compact shoulders, high waist, 56% slim tapered legs)` |

---

## 三、《鸣潮·星炬学院》主角官方原皮母卡签收锁表（产线 A 实时进度）

> **最高铁律**：未经制片人（`P0`）亲口明确签收，严禁擅自覆盖 `assets/lookdev/` 或写入生产 `series.yaml`！

- **Card #1 · 爱弥斯（Aemeath）**：
  - 面部特写母卡：[aemeath_face_v09_master.png](file:///D:/Flow/templates/wuwa_aemeath_demo/assets/lookdev/aemeath_face_v09_master.png)（已封版，全剧 10 分画工标尺）
  - 官方原皮全身候选母卡：`output/lookdev_v4_canon/aemeath/outputs/canon_v05.png`（`9.2/10 PASS`，待终审签收锁版）
- **Card #2 · 琳奈（Lynae）**：
  - **状态**：✅ **已由制片人（P0）正式签收锁版**！
  - **封版母卡**：[lynae_canon_v06_master.png](file:///D:/Flow/templates/wuwa_aemeath_demo/assets/lookdev/lynae_canon_v06_master.png)（`768×1376`，升级版 `A5` **`9.1/10 PASS`**，下肢 `56.8%` / 小腿 `25.3%` 零缩水，深邃无边框星夜影棚 + 双肩滑落半穿青粉全息幻彩夹克 + 冰薄荷领带 + 10 指全见 + 9/9 非对称准确）
  - **独立工程与留档**：`wuwa_v4_canon_lynae` ｜ 账本：[manifest.json](file:///D:/Flow/output/lookdev_v4_canon/lynae/manifest.json) ｜ 无框 3D 基准：[lynae_3d_fullbody_ingame.png](file:///D:/Flow/templates/wuwa_aemeath_demo/assets/ingame_3d/lynae_3d_fullbody_ingame.png)
- **Card #3 · 男漂泊者（Male Rover）**：
  - **独立工程**：`wuwa_v4_canon_rover`（待 Card #2 签收后启动），锚定官方原皮（去武器）与 18 岁清俊利落少年骨相。
