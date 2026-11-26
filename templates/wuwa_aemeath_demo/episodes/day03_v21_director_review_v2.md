# 《Day 3｜爱弥斯掏出秘密武器准备破门，结果……（v2.1）》Phase 1 + Phase 2A 总导演二轮终审裁定单（Rev 2 核销放行版）

- **签发岗位**：Flow Film Studio v2.1 · 第 2 岗【总导演（Director）】
- **权责声明**：严格遵守 [crew_protocol.md](file:///D:/Flow/templates/wuwa_aemeath_demo/crew_protocol.md)「写 / 拍 / 审」三权分立铁律——本导演已完成对 Rev 2 建筑平面总图与定稿剧本的逐行交叉复核、三维针孔 `VFOV` 透视复算及底层流水线 [pipeline.py](file:///D:/Flow/flow_studio/pipeline.py) / [qc.py](file:///D:/Flow/flow_studio/media/qc.py) 编译兼容性核查，**未对任何既有受审文件做一字修改**，谨此独立签发二轮终审裁定单。
- **受审交付物（Rev 2 整改定版）**：
  1. 全屋 2D 建筑户型与 10 机位三维调度总图：[day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md)（Phase 2A · Rev 2）
  2. 四幕 25 镜文学与可执行分镜剧本：[day03_v21_script.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md)（Phase 1 · Rev 2）
- **核销对标基准**：
  1. 首轮总导演审单（5B + 4M + 5m）：[day03_v21_director_review.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_director_review.md)
  2. 首轮剧场审核人审单（8B + 3M + 2m）：[critic_phase2a_floorplan_review.md](file:///D:/Flow/output/day03_v21/qc/critic_phase2a_floorplan_review.md)
  3. 角色与世界观圣经：[lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md)、[series.yaml](file:///D:/Flow/templates/wuwa_aemeath_demo/series.yaml)
- **二轮终审最终裁决**：**`APPROVED FOR PHASE 2B`（准予呈报制片人审批，并推进 Phase 2A 零点数空景级联拍摄与 Phase 2B 认图排站位 Staging！）**
- **残余问题统计**：**`0` 项 Blocker** ｜ **`0` 项 Major** ｜ **`0` 项需返工 Minor** ｜ **`3` 项下阶段强制执行备忘（`Note N-01 ~ N-03`，含 Phase 3 `continuity_refs` 尾帧链编译纠偏令）**

---

## 一、导演二轮终审总评（Director's Final Verdict）

美术指导与首席编剧在 Rev 2 中交出了一份**工业级严丝合缝的跨岗协同答卷**。首轮双轨联审暴露的「7 镜机位错位、入户门开向互搏、16:9 真实 `VFOV` 标尺失真、客餐厅中置隔墙卡死餐椅、走廊透视左右颠倒与主卧门锁越轴、深灰墙玄关吸光黑洞、抓包戏默片泄气」等全部病灶已被连根拔除：

1. **四项制片合并裁决双端 100% 闭环零分歧**：入户防盗门统一「东合页向北外开 `35cm`」、全屋墙漆统一提亮为高漫反射「浅冷雾灰 `#8E99A4`（`LRV ≈ 32%`）」、客餐厅拆除中置实心隔断升级为「`7.24m × 4.60m` 开放式大横厅 + 一白一深炭灰早餐双杯」、漂泊者主卧门镜像翻转为「东合页向南内开、西沿（`SCREEN-RIGHT`）装黑晶锁+哑光银把手」——两份文档从总表、YAML/JSON 坐标到逐镜中英文 Prompt 均实现 **100.0% 同步，零旧词残留**。
2. **戏剧笑点、高甜金句与时长呼吸感全面立住**：`s07~s09` 补回「雪绒破门协议，启动！」与「我在检测门锁固件！」两句灵魂台词后，紧接 `s10` 餐桌无声盯视破功坏笑，前半场喜剧钩子彻底咬合；Act 4 将 `s20/s21` 收紧至 `4.3s + 4.3s` 消除慢动作塑料感，全片 25 镜原始总长精准锁死 **`120.0s`**（净长 **`119.1s`**），18 句对白余量全部稳居 **`+1.93s ~ +3.14s`**，9 句经典金句一字未改。
3. **唯一需跨阶段拦截的工程接口细节已前置锁定**：复核检出剧本第 6 节中 `s17 / s20 / s25` 的 `continuity_refs` 指向了尾帧链子镜 `s15`，`s23 / s24` 指向了尾帧链孙镜 `s22`（因尾帧链镜头在 `--stage keyframes` 阶段不生成独立关键帧图，会导致连续性参考图静默落空）。**该项属于纯流水线引用键映射，无需打回剧本重改，已在本裁定单第五节签发为【Phase 3 摄影组 YAML 编译强制纠偏令 `Note N-01`】，编译时一步到位修正即可。**

---

## 二、制片合并裁决 × 首轮「5 Blocker + 4 Major + 5 Minor」逐条核销账本

### 2.1 四项跨轨合并裁决一致性核验（`floorplan.md` ↔ `script.md`）

| 合并裁决项 | [day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md) 落地实况 | [day03_v21_script.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md) 落地实况 | 双端严丝合缝结论 |
| :--- | :--- | :--- | :---: |
| **① 入户防盗门统一「东侧合页向北外开 `35cm`」** | `door_foyer_entrance`（L80, L432–435, L905–925）：东外框合页 `(8960, 2280)`，`single_swing_outward_north` 向北外开入 `public_elevator_hall`；外开 `24.5°` 净门缝 **`350 mm`**，玄关内零占空、`C01/C02` 射线零遮挡 | L23, L63, L132 场头锁死东合页向北外开 `35cm`；`s01`（L138, L143）门内握黄铜把手**向外（向北）轻推开 `35cm`**；`s05`（L200, L205）琳奈在门外**顺手向前轻推外开门扇带合落锁**，刚体力学方向完全自洽 | ✅ **100% 一致**<br>（0 内开/拉门矛盾） |
| **② 全屋墙漆统一提亮为浅冷雾灰 `#8E99A4` (`LRV≈32%`)** | 全文（L9, L96, L195, L582–586）锁定浅冷雾灰墙 `#8E99A4`（受光 `#A2ACB6` / 暗部 `#727D88`）+ `#98A1AA` 岩板砖 + `60mm` `#22262A` 炭黑踢脚线 + 灯具 100% 断电 | 全文（L22, L131, L233, L295, L367, L471, L573）锁定 `#8E99A4 / #A2ACB6 / #727D88` + `#98A1AA` 地砖 + `#22262A` 踢脚线，旧色号 `#46525E` / `#4A5560` **0 残留** | ✅ **100% 一致**<br>（根治 `s06` 玄关黑洞） |
| **③ 拆除中置隔断改为 `7.24m` 开放大横厅 + 东南晨光 + 早餐双杯** | 拆除旧中置隔墙，打通 `7.24m × 4.60m`（`33.30㎡`）客餐大横厅；餐椅退距 `700mm / 680mm ≥ 650mm`；挂画与断电落地灯移至南中 `960mm` 翼墙柱北向面（无反物理左墙硬光斑，`5800K` 东南晨光由左后窗斜射桌面与右侧西实墙）；增配左白牛奶杯 `#F4F6F8` + 右深炭灰咖啡杯 `#3A3F45` | L21–23, L295–296 及 `s10~s25` 全面同步无隔墙开放大横厅、东南斜射晨光路径（清零“左墙日晒硬光斑”）、窗外星炬学院调性未来都市晨景，以及【左白牛奶杯 + 中左牛角包篮 +（`s15+` 平躺银卡）+ 右深灰咖啡杯】守恒 | ✅ **100% 一致**<br>（空间/光学/生活感三赢） |
| **④ 主卧门镜像翻转「东合页向南内开 · 西沿黑晶锁」** | `door_rover_master`（L84, L324–333, L927–946）：`860×2100mm` 浅冷鸽灰平板门 `#9EA7B0` + `25mm` 黑门套，东合页 `(4680, 6240)` 向南内开（东留 `160mm` 门垛），西沿 `(3900, 6120)`（`SCREEN-RIGHT`）装黑晶锁 `106–122cm` + `100cm` 哑光银把手 | L23, L236, `s07`（L243, L247）左爱弥斯猫腰朝右刷右沿（西沿 `x=54.1%`）黑晶锁，`s09`（L276–284）锁定“左挂画 → 左中餐厅门洞 → 漂泊者 → 爱弥斯 → 最右西沿黑晶锁”顺承轴线 | ✅ **100% 一致**<br>（彻底根除走廊越轴） |

### 2.2 首轮总导演审单 14 项问题（5B + 4M + 5m）逐条核销表

| 首轮编号 | 级别 | 首轮问题摘要 | Rev 2 核销验证结果 | 状态 |
| :---: | :---: | :--- | :--- | :---: |
| **`B-01`** | Blocker | 玄关 `s02/s03/s04` 机位错位，剧本 `s03` 残留已废除的 `door_close_lock` | 剧本全文 `door_close_lock` 出现次数 = **`0`**；`s03` 正式归入 `C02: door_threshold`（`close_up`），两份文件双向锁定 `C01(s01,s06)`、`C02(s02,s03,s05)`、`C03(s04)` | ✅ **已核销** |
| **`B-02`** | Blocker | 入户门内外开打架，且旧 `C02` 视线被内开门扇 100% 挡死琳奈 | 合并裁决改为向北外开 `350mm`（`24.5°`），重设 `C02 (7900,3780,1360, aim 278°, 30mm)` 直穿无遮挡外开门缝拍 `(8180,2220)` 琳奈（`x=53.2%, y=16.1%`），`s01` 外推开门、`s05` 门外顺推关门完全自洽 | ✅ **已核销** |
| **`B-03`** | Blocker | 走廊 `s07/s08` 机位对调冲突，`C05 (corridor_medium)` 使用次数为 0 | 剧本与平面图完全对齐：`s07 → C06 (bedroom_lock_close)`、`s08 → C05 (corridor_medium, 37° 跨轴防跳切)`、`s09 → C04 (corridor_wide)` | ✅ **已核销** |
| **`B-04`** | Blocker | 旧 `C08 (angle_left_seat)` 朝 `+31°` 撞东隔墙，漏拍 100% 落地窗与 `s16` 银卡 | 重设 `C08 (7540,4860,1180, aim 95.5°, pitch -5.5°, 35mm)`：左椅爱弥斯 `(21.5%, 21.0%)`、左后熄灭落地灯 `(17.6%, 16.2%)`、中右全景纱帘窗 `(28%~100%)`、右下牛奶杯/面包篮/`s16` 平躺银卡 `(75.6%, 69.3%)` 全部落入 `2.05:1` 安全框 | ✅ **已核销** |
| **`B-05`** | Blocker | 平面图误将 `s17` 与 `s24` 绑入朝西空墙机位 `C09` | 平面图（L129, L143, L293, L1410）与剧本（L81, L332, L539）严格锁死 **`C09` 全片仅拍 `["s12"]` 1 镜**（`z=1.19m` 坐姿视高），`s17` 归 `C07`、`s24` 归 `C10` | ✅ **已核销** |
| **`M-01`** | Major | 餐厅 ASCII 图左右颠倒、走廊方位写反、`s14` 与 Act 4 餐桌南北侧笔误及穿桌动线 | ASCII 图（L66–73）已正位；剧本餐厅连通走廊改为“右后方敞开门洞”（L295）；`s14` 改为“沿餐桌靠窗南侧（`Y≈7.42m`）绕行”（与 JSON 动线 `[5865,7420]→[7480,7220]` 零穿桌一致）；Act 4 改为“餐桌南侧落地窗前”（L472） | ✅ **已核销** |
| **`M-02`** | Major | `C03` 南厅被墙挡、`C04` 门洞挡桌、`C05` 误写盲区挂画、`C06` 门锁挤人 | 玄关西墙收至 `Y=3960` 打通 `C03` 远左南厅晨光过道；走廊拉长至 `3.16m` 修正 `C04` 横向透视顺序；`C05` 彻底剔除盲区挂画与被挡南窗；`C06` 配合主卧门西沿右锁实现左人 (`36.9%`) 右锁 (`54.1%`) 黄金构图 | ✅ **已核销** |
| **`M-03`** | Major | 剧本残留旧场景映射名，未统一正式场景 ID | 两份文档 100% 锁定唯一正式场景 ID：**`apt_foyer`、`apt_corridor`、`apt_dining`**（旧名残留 = `0`） | ✅ **已核销** |
| **`M-04`** | Major | `s07~s09` 哑剧缺失角色灵魂笑点，问答断头 | 补回 `s07`「嘿嘿，雪绒破门协议，启动！」与 `s09`「没、没什么！我在检测门锁固件！」，衔接 `s10` 静搭杯旁盯视破功；同步收紧 `s20/s21/s23/s24`，全片精确配平 `120.0s` | ✅ **已核销** |
| **`m-01`** | Minor | `s01` 琳奈误用漂泊者专属昵称「小爱」 | `s01`（L96, L146）及第三节称呼表（L53）已改为 **`「爱弥斯，你要的外援送到啦！」`**，严守 [lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md#L55) 规范 | ✅ **已核销** |
| **`m-02`** | Minor | `s10` 端杯/放杯动作易诱发 I2V 双杯幻觉 | `s10`（L304–309）锁死“双杯全程静置桌面不被拿起，漂泊者白绷带左手静搭深炭灰咖啡杯旁” | ✅ **已核销** |
| **`m-03`** | Minor | `s04` 爱弥斯站位偏右挤压视线且缺右太阳穴裸露提示 | `s04`（L184, L188）改为 `SCREEN-LEFT-CENTER (x=45.9%)` 朝右，显式写明 `bare right temple facing camera, cyan-white feathered clip strictly on far-side left temple` | ✅ **已核销** |
| **`m-04`** | Minor | 墙面色号 `#46525E` vs `#4A5560` 不一 | 随合并裁决全量统一升级为 `#8E99A4` 色卡体系，双端零差异 | ✅ **已核销** |
| **`m-05`** | Minor | 户型图 JSON 多边形与剪力墙重叠 | 11 个房间多边形与 29 段墙体交集 `0.0000 ㎡`、死腔 `0.0000 ㎡`，厨卫卧厅净距全达标 *(注：平面图末行 L1477 代码块闭合少写两个反引号，JSON 本体 L553–1476 完全合法，无需返工)* | ✅ **已核销** |

*（附核：老影评家 [critic_phase2a_floorplan_review.md](file:///D:/Flow/output/day03_v21/qc/critic_phase2a_floorplan_review.md) 提出的厨房冰箱穿剪力墙、公卫 `32cm` 马桶间距与 `0.35㎡` 死腔、主次卧缺床头柜/衣柜、次卧门垛防撞及全机位 `16:9 VFOV` 重算等全部建筑与几何硬伤，亦已在 [day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md) Rev 2 中 100% 整改闭环。）*

---

## 三、25 镜机位归属、18 句对白公式、9 句金句与 `120.0s` 时长独立复算

### 3.1 10 台摄影机（`C01 ~ C10`）× 25 镜唯一归属与三维参数核对
经逐表比对 [day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md#L126-L144)（第 4.1 表、第 5.2 节 `series.yaml`、第 7 节 JSON `cameras`）与 [day03_v21_script.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md#L69-L120)（第 4.2 表、第 5 节自检总表、第 6 节逐镜分镜），全部 10 台机位的 `(x, y, z)`、`aim_deg`、`pitch_deg`、`focal_mm` 及 25 镜归属 **100.0% 双向唯一对齐**：
- **`apt_foyer`（6 镜 = `28.2s`）**：`C01 entry_wide` → `["s01", "s06"]` ｜ `C02 door_threshold` → `["s02", "s03", "s05"]` ｜ `C03 entry_reverse` → `["s04"]`
- **`apt_corridor`（3 镜 = `14.3s`）**：`C06 bedroom_lock_close` → `["s07"]` ｜ `C05 corridor_medium` → `["s08"]` ｜ `C04 corridor_wide` → `["s09"]`
- **`apt_dining`（16 镜 = `77.5s`）**：`C07 master_wide` → `["s10", "s14", "s15", "s17", "s25"]` ｜ `C08 angle_left_seat` → `["s11", "s13", "s16", "s18", "s19"]` ｜ `C09 angle_right_side` → `["s12"]`（唯一 1 镜） ｜ `C10 window_standing_medium` → `["s20", "s21", "s22", "s23", "s24"]`

### 3.2 时长配平、18 句对白硬门与原生音频纯净度复算
1. **总时长与分幕账本**：`Act 1 (28.2s) + Act 2 (14.3s + 19.2s = 33.5s) + Act 3 (29.0s) + Act 4 (29.3s)` = **`120.0s`**（分毫不差）；单镜分布 `4.3s ~ 5.5s`（100% 落在 `[4.2s, 5.5s]` 硬门区间）；扣除 `s07`、`s10` 两处 `0.45s` 跨场 `dissolve` 后成片净长 **`119.1s`**。
2. **18 句对白 + 7 镜留白公式复核**：
   - 发声分布：`aemeath` 9 句（`s04, s06, s07, s09, s11, s13, s16, s19, s23`）+ `rover` 6 句（`s08, s12, s15, s18, s22, s24`）+ `lynae` 3 句（`s01, s02, s05`）= **18 句**；纯动作留白 7 镜（`s03, s10, s14, s17, s20` 及硬门零台词镜 **`s21, s25`**）；
   - 字数与余量硬门：18 句纯汉字数介于 **`7 ~ 14` 字**（符合 `6~14`），含标点总字数介于 **`8 ~ 15` 字**（符合 `<= 16`），实际表演余量 `target_duration - 纯汉字/4.5` 全数落在 **`+1.93s`（`s08`）~ `+3.14s`（`s23`）**，100% 超越 [qc.py](file:///D:/Flow/flow_studio/media/qc.py#L224) `+1.30s` 静态门限及剧组 `+1.80s` 优选线；
   - **9 句经典高甜金句（`s11, s12, s13, s15, s16, s18, s19, s22, s23`）**：逐字逐标点复核 **100% 原味锁死**；
   - **原生音频零配乐污染**：全片 25 镜 `emotion` 与 `sfx_prompt` 扫描确认零 `music / soundtrack / melody / singing / chime / shimmer` 污染词（`s07` 电子锁音效已严格采用 `clean futuristic electronic scan beep, subtle digital pulse click`）。

---

## 四、角色解剖学左右锁与三维运动学终验（重点：男漂泊者左右臂）

对照 [lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md#L24-L46) 与 [series.yaml](file:///D:/Flow/templates/wuwa_aemeath_demo/series.yaml#L50-L161) 核验全片 25 镜人体朝向与手部动作：

1. **男漂泊者（`rover` · `178cm`｜唯一真值：严格仅解剖学左小臂缠白绷带+黑手套，右小臂卷袖裸肤零白绷带+黑手套）**：
   - **`s08, s09`（走廊朝右望向主卧门前爱弥斯）**：靠近北侧/西北镜头的近外侧手臂明确锁死为**卷袖裸肤无白绷带的右小臂**，朝向走廊内侧的远端手臂为**缠白绷带的左小臂**（`s09` 剧本第 278 行已修正为“靠近北侧镜头的右外侧”）；
   - **`s10, s12`（坐右餐椅朝左望向爱弥斯）**：近北侧镜头前侧桌沿手臂为**缠白绷带的左小臂**（静搭在深炭灰咖啡杯旁，零端杯动作），靠南窗内侧为**裸肤右小臂**；
   - **`s14, s15, s17, s18`（沿餐桌靠窗南侧绕至左椅右侧 `(7.48m, 7.22m)` 面朝西北偏左）**：因走餐桌**靠窗南侧（桌后）**，近桌面侧恒为**缠白绷带的左手**（`s15` 第 1 拍顺手抽走银卡平放于面包篮右侧 `x=51.9%, y=67.6%`，`s17` 轻撑桌沿），靠窗/靠椅背侧恒为**裸肤无白绷带的右手**（`s15` 第 2 拍顺手轻揉爱弥斯发顶，`s17` 轻搭 `81cm` 椅背上缘）——**双臂各司其职、零胸前交叉打架**；
   - **`s20 ~ s25`（餐桌南侧落地窗前与爱弥斯面朝北并立）**：爱弥斯居 `SCREEN-LEFT`、漂泊者居 `SCREEN-RIGHT`（`15cm` 半头差）；靠近爱弥斯的内侧手臂为**裸肤无白绷带的右臂**（`s21~s25` 被爱弥斯双手紧挽并靠肩），位于 `SCREEN-RIGHT` 外侧前景的手臂为**缠白绷带的左小臂**（`s24` 自然抬起外侧白绷带左手虚点鼻尖，丝毫不牵动被挽住的右臂）。
2. **爱弥斯（`aemeath` · `163cm`）与琳奈（`lynae` · `165cm`）非对称配饰锁**：
   - 爱弥斯左太阳穴青白羽毛发夹、高马尾左侧发光羽翼饰与左胸杯金四角星徽在 `s04`（朝右，显式写明近镜头右太阳穴裸露）、`s06/s09`（朝左，左太阳穴朝近镜头）、`s11/s13/s16/s18/s19`（左椅 `3/4` 朝右）及 `s21/s23`（窗前贴肩）全镜自洽无镜像；
   - 琳奈左太阳穴银骷髅发夹、左耳发光青星吊坠耳环与左侧细辫在 `s01/s02/s05`（门外 `3/4` 正面朝左）均准确位于近镜头偏右侧，左手拎涂鸦手提袋、右手取卡递卡推门完全顺手。

---

## 五、下阶段（Phase 2A/2B → Phase 5）总导演强制执行备忘（Notes）

### 📌 `[Note N-01]` 【Phase 3 摄影组 YAML 编译强制纠偏令】严禁 `continuity_refs` 指向尾帧链镜头 `s15 / s21 / s22`！
- **底层机制诊断**：核查流水线源码 [pipeline.py](file:///D:/Flow/flow_studio/pipeline.py#L125-L130) 与 [pipeline.py](file:///D:/Flow/flow_studio/pipeline.py#L268-L274)，凡标记 `chain_from_prev_last_frame: true` 的尾帧链镜头（本集为 **`s15`、`s21`、`s22`**）在 Phase 4（`--stage keyframes`）阶段 `needs_kf = False`，**不会生成独立关键帧图像**（其首帧直至 Phase 5 `--stage videos` 才从上游视频精确切点提取）；同时静态检查器 [qc.py](file:///D:/Flow/flow_studio/media/qc.py#L127-L152) 不会对引用尾帧链镜头的 `continuity_refs` 报错，将导致下游镜头在 `--stage keyframes` 收集参考图时因 `ref_rec.keyframe_path == None` 而**静默丢失跨镜连续性视觉锚点（`has_continuity_ref = False`）**！
- **剧本现存误引定位**（**无需打回修改 [day03_v21_script.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md)**，由摄影组在 Phase 3 编译 `day03_v21.yaml` 时直接按右列强制覆写）：

| 镜号 | 剧本原文位置与属性 | 剧本现写 `continuity_refs` | **Phase 3 YAML 编译强制覆写值** | 相机包含树与视觉锚定依据 |
| :---: | :--- | :---: | :---: | :--- |
| **`s17`** | [day03_v21_script.md:422](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md#L422)<br>`apt_dining:master_wide` (`medium`, `chain=false`) | `["s15"]` *(误引链子镜)* | **`["s14"]`** *(或 `["s10"]`；首选 `["s14"]`)* | `s14` 为同机位 `C07` 在 Phase 4 实拍的 `wide` 母镜（`wide → medium` 合规），已精确锚定“漂泊者站于左椅爱弥斯身旁、右椅空出”的双人同侧构图；桌面平躺银卡由 `s17` Prompt 显式写出 |
| **`s20`** | [day03_v21_script.md:479](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md#L479)<br>`apt_dining:window_standing_medium` (`medium`, 链 #2 源头) | `["s15"]` *(误引链子镜)* | **`["s14"]`** *(或 `["s10"]`)* | 挂载餐厅已喊卡 `wide` 全景母镜（`wide → medium` 合规）锁定全屋色调与双人服装一致性，叠加 `C10` 空景底图与 Prompt 锚定画底 `y=83.6%` 平躺银卡 |
| **`s23`** | [day03_v21_script.md:523](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md#L523)<br>`apt_dining:window_standing_medium` (`close_up`, `chain=false`) | `["s22"]` *(误引链孙镜)* | **`["s20"]`** | `s20` 为同机位 `C10` 在 Phase 4 唯一真实生成的窗前双人站立 `medium` 关键帧（`medium → close_up` 黄金包含树），100% 锁死冷雾灰纱帘背景与双人相对站位 |
| **`s24`** | [day03_v21_script.md:539](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md#L539)<br>`apt_dining:window_standing_medium` (`close_up`, `chain=false`) | `["s22"]` *(误引链孙镜)* | **`["s20"]`** | 同 `s23`，挂载同机位 `C10` 源头母镜 `s20` 关键帧，确保 `s23 ↔ s24` 窗前双人近景光影与衣物褶皱高度统一 |
| **`s25`** | [day03_v21_script.md:555](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_script.md#L555)<br>`apt_dining:master_wide` (`wide`, `chain=false` 收束全景) | `["s15"]` *(误引链子镜)* | **`["s10"]`** 或 **`["s14"]`** *(推荐 `["s14"]`)* | 严守 [qc.py](file:///D:/Flow/flow_studio/media/qc.py#L140-L151) `wide → wide` 铁律，由同机位 `C07` 实拍全景锁死全屋仅 2 把餐椅与桌面双杯+面包篮比例，再由 Prompt 锚定平躺银卡与窗前双人终态 |
| *`s15/s21/s22`* | 尾帧链子镜/孙镜 (`chain_from_prev_last_frame: true`) | `["s14"]` / `["s20"]` / `["s21"]` | **`[]`** *(清理冗余)* | 尾帧链镜头首帧直接由上游视频切点提取，置空 `continuity_refs` 避免 `s22` 引用无独立关键帧的 `s21` 造成阅读歧义 |

> *附：走廊 `s09`（`corridor_wide`, `wide`）现设 `continuity_refs: ["s08"]`（`medium → wide` 在 `qc.py` 零警告合规）；Phase 4 实拍 `s09` 时若发现 `s08` 半身中景垫图轻微拉近 `C04` 广角景别，摄影组可直接将 `s09` 设为 `continuity_refs: []`，纯靠 `apt_corridor_corridor_wide` 空景母板 + 双角色主参考图锁死 `3.16m` 全身长廊比例。*

### 📌 `[Note N-02]` Phase 2A 空景 4 步级联生成与 Phase 2B「认图排站位 Staging」验收红线
1. 摄影组开机前须先将 [day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md#L165-L523) 第 5.2 节 `apt_dining / apt_corridor / apt_foyer` 三大正式场景块合入 [series.yaml](file:///D:/Flow/templates/wuwa_aemeath_demo/series.yaml)，严格遵循第 5.1 节 **4 步母空间级联顺序**（`C07` 全宅零污染母本 → 餐厅 3 子机位 → 走廊 `C04→C05/C06` → 玄关 `C01→C02/C03`）生成 10 张 0 点数空景底图。
2. 10 张空景出齐后，必须经 **剧场审核人（Critic）** 与 **美术指导（Art & Staging）** 完成像素级核尺并签发 `staging.md` 方可进入 Phase 3/4，重点一票否决项：
   - 全屋 `#8E99A4` 浅冷雾灰墙色、`#98A1AA` 岩板地砖、`60mm` 炭黑踢脚线跨三空间色温一致，**全屋 10 图人工灯具/落地灯/吊灯/灯带 100% 断电黑灭**；
   - `C07` 开放式横厅左侧无中置实心隔墙、无前景吧台遮挡，餐桌**严格仅 2 把木椅**，桌面精准呈现【左纯白小牛奶杯 + 中左藤编牛角包篮 + 右深炭灰咖啡杯】且**零花瓶零绿植**；
   - `C04/C06` 浅冷鸽灰主卧门**西沿（`SCREEN-RIGHT`）**装黑晶锁与 `100cm` 哑光银把手，零胡桃木、零鞋柜、零多余黑门洞；
   - `C01/C02/C03` 玄关深胡桃木防盗门符合向北外开结构，两侧实墙**严格零室内高气窗**。

### 📌 `[Note N-03]` Phase 4 / Phase 5 尾帧链源头必先喊卡与高危手部白模预备
- **尾帧链源头铁律**：`s14`（尾帧链 #1 源头）与 `s20`（尾帧链 #2 源头）在 Phase 4 关键帧与 Phase 5 视频阶段必须优先生成、经本导演逐帧验看精确切点尾帧（确认 `s14` 尾帧未提前摸卡、`s20` 尾帧未提前挽臂）正式喊 `CUT / PASS` 后，方可提取尾帧推进 `s15` 与 `s21→s22`。
- **姿态白模熔断预备**：`s03`（外开门缝双手交接银卡）、`s15`（白绷带左手抽卡放桌 + 裸肤右手揉头）、`s18`（`12cm` 齐平贴耳）、`s21`（双手紧挽无绷带右臂贴肩）若首轮 Take 1 出现手部穿模或男漂泊者左右臂绷带镜像漂移，Take 2 严禁原词盲抽，立即挂载三维姿态白模定向重拍。

---

**总导演签字**：Flow Film Studio v2.1 · Director  
**签发结论**：**`APPROVED FOR PHASE 2B`（Phase 1 Rev 2 剧本 & Phase 2A Rev 2 建筑平面总图联合终审通过）**
