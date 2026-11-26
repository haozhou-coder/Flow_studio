# 《鸣潮·星炬学院同居日常》Day 3 文学与分镜定稿剧本（v2.1 · Rev 2 终审定版）

> **剧组版本**：Flow Film Studio v2.1（「写 / 拍 / 审」三权分立 · 100% 对齐施工图级 Rev 2 建筑平面与三维光线追踪真值）  
> **执笔岗位**：第 3 岗 · 首席编剧（Screenwriter）  
> **分集编号**：`day03_v21`  
> **正片标题**：**《Day 3｜爱弥斯掏出秘密武器准备破门，结果……》**  
> **空间唯一真值依据**：[day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md)（Phase 2A · Rev 2 终审定版）、[day03_v21_director_review.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_director_review.md)、[critic_phase2a_floorplan_review.md](file:///D:/Flow/output/day03_v21/qc/critic_phase2a_floorplan_review.md)、[lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md)  
> **版本状态**：**Phase 1 · Rev 2 跨岗零冲突闭环定版（25 镜机位、门向、浅冷雾灰色卡、东南晨光路径、早餐双杯道具、18 句对白公式与 `120.0s` 总长 100.0% 验算通过）**

---

## 一、剧集立项卡（Project & Continuity Master Card）

| 立项维度 | v2.1 · Rev 2 锁定参数与硬性创作边界 |
| :--- | :--- |
| **所属系列** | `wuwa_aemeath_7days`（《鸣潮·星炬学院连续漫剧系列》） |
| **演出模式** | **实体同框轻喜剧高甜模式**（星炬学院和平同居日常，三人均为真实物理实体同框互动，严禁电子幽灵穿墙/半透明特效） |
| **画幅与时长** | 16:9 电影母版（`2.05:1` 遮幅安全框 `x ∈ [4%, 96%]`、`y ∈ [7%, 93%]`，兼容 9:16 竖版裁切）｜共 **25 镜（`s01 ~ s25`）**｜原始总长 **`120.0s`**（含 `s07`、`s10` 两处 `0.45s` 跨场叠化后成片净长 **`119.1s`**） |
| **一句话梗概（Logline）** | 同居第三天清晨，爱弥斯从门外神助攻琳奈手中接过专破卧室锁的「特制万能门卡」，潜入内部卧室走廊偷刷漂泊者主卧门电子锁，刚喊出“雪绒破门协议启动”便被当场抓包、结巴狡辩“检测门锁固件”；餐桌对峙中她憋不住亮出王牌却被温柔没收，正鼓腮抗议又要失眠时，漂泊者俯身贴耳一句“谁说今晚要锁门了”瞬间反杀，并立下“同盖一条被子不许乱动”的高甜约法三章。 |
| **核心情绪钩子** | 前 12 秒外开门缝特工送卡立 Flag → 33 秒主卧门外中二启动即被抓现行嘴硬狡辩 → 74 秒餐桌温柔缴械假刀 → 88 秒齐平贴耳低音反撩 → 105 秒一气呵成挽臂贴肩俏皮反将 |
| **全屋建筑指标与正式场景 ID** | **同一套高层轻奢两室两厅一厨一卫边户精装公寓**（图面建筑面积 **`97.87㎡`** / 套内建筑面积 **`93.67㎡`** / 户内 9 大功能区净使用面积 **`80.57㎡`**，含门洞可通行地砖总净面积 **`81.27㎡`**，平顶净高 **`280cm`**）：包含南向双联开放式客餐一体大横厅 **`7.24m × 4.60m`（`33.30㎡`，彻底拆除中置实心隔断墙！）**、北向明厨 **`8.21㎡`**（配双联动透明玻璃推拉门）、三段式干湿分离明卫 **`4.37㎡`**（`1.68m × 2.60m`，配吊轨长虹玻璃移门与高窗台磨砂窗）、私密卧室直走廊 **`3.79㎡`**（`1.20m × 3.16m`）、漂泊者南向主卧套间 **`17.23㎡`**（含 `3.12m` 通顶衣柜与双床头柜）、爱弥斯北向次卧 **`11.36㎡`**（配齐 `1.50m` 双人床与 `1.80m` 专属通顶衣柜）、入户玄关 **`2.30㎡`** 及门外独立公共候梯凹厅 **`3.65㎡`**。<br>**正式场景 ID 唯一锁定**：**`apt_foyer`、`apt_corridor`、`apt_dining`**（直接对应 `series.yaml` v2.1 正式场景块，彻底废止任何旧版脏场景映射名）。 |
| **全屋浅冷雾灰色卡与东南晨光铁律** | 1. **硬装色卡硬锁**：全屋玄关、走廊、客餐厅统一采用高漫反射率**超哑光高级浅冷雾灰微肌理艺术漆 `#8E99A4`**（晨光受光面 **`#A2ACB6`**、背光暗部 **`#727D88`**，**`LRV ≈ 32%`**）+ **`800×800mm` 哑光冷雾灰微水泥质感岩板砖 `#98A1AA`（`LRV ≈ 35%`）** 全屋无门槛通铺 + **`60mm` 深炭黑极窄金属踢脚线 `#22262A`** + `280cm` 冷雾白无灯槽极简平顶 **`#DCE2E8`**（严禁奶油风、暖黄木地板、波导线、玄关侧墙室内高气窗或多余黑门洞）。<br>2. **清晨 `07:30–08:30` 东南纯自然光路径**：**全屋吸顶灯、嵌入式筒灯、餐厅吊灯、三脚架灰布罩落地灯、暗藏 LED 灯带、电视屏幕 100% 断电关闭**！清晨太阳位于**东南方（方位角 `105°~112°`，高度角 `20°~28°`）**；在面朝正南（东左西右）的餐厅镜头中，**`5800K` 清冽晨光从左后方（`BACK-LEFT` 东南双联全景落地窗与 `#8A96A3` 冷雾灰纱帘）斜射向右前方**，照亮深炭木餐桌面、冷雾灰岩板砖地面，并在**右侧（`SCREEN-RIGHT`）无窗浅冷雾灰西向分户实墙上切出柔和晨光受光面（`#A2ACB6`）**；左后方两窗间 `960mm` 承重翼墙柱北向面处于柔和室内漫射光中（**严禁描写“清晨阳光直射左墙”的反天体物理词！**）。窗外微雾远景呈现契合《鸣潮》**拉海洛 / 星炬学院（Startorch Academy）调性的清爽未来学园都市天际线剪影**（`#CFD9E2`）。 |
| **三大实拍空间门向与道具守恒锁** | 1. **`apt_foyer`（北侧入户玄关，`s01 ~ s06`）**：`960×2100mm` 深胡桃木竖纹重型防盗门（`#3A2A22`）**东侧合页 `(8960, 2280)`、向北外开**入独立公共候梯凹厅！门扇西沿（面朝北拍即左沿）装竖向长条黑晶锁（暗态待机）+ `100cm` 拉丝黄铜执手；`s01` 爱弥斯从门内**向外轻推开一道 `35cm`（`24.5°`）净门缝**（玄关内部 100% 零占空、零门板挡脸、零撞膝），`s05` 琳奈在门外**顺手轻推外开门扇带合落锁**；西侧满高无窗实墙靠立 `1200×350×900mm` 深胡桃木净空矮鞋柜；南口 `Y=3.96m` 无遮挡直通 `7.24m` 大横厅（`-0.45 EV`，`s06` 关门后依然清透明亮）。**爱弥斯绝不在入户防盗门上测试或刷卡！**<br>2. **`apt_corridor`（内部私密卧室直走廊，`s07 ~ s09`）**：净宽 `1.20m × 净长 3.16m`（`-0.35 EV`）。面朝南偏东（`C04`）真实透视顺序：**`FAR SCREEN-LEFT` 近处走廊东墙北段两幅黑白几何小画 → `SCREEN-LEFT-CENTER` 远处通往阳光餐厅的 `1.80m` 无框敞开门洞 → `SCREEN-RIGHT` 漂泊者紧闭的 `860×2100mm` 浅冷鸽灰哑光平板主卧门（`#9EA7B0`，配 `25mm` 炭黑极窄门套 `#22262A`）**。**主卧门镜像翻转硬锁**：**东侧合页（左沿）向南内开贴主卧东墙**，**西沿（面朝南看即门扇右沿 `SCREEN-RIGHT`）装紧凑型黑晶电子刷卡锁（`106–122cm`）+ `100cm` 拉丝哑光银执手**！次卧门与明卫位于镜头后方盲区，画内严格零多余门洞、零鞋柜。<br>3. **`apt_dining`（南向开放式大横厅·餐厅区，`s10 ~ s25`）**：东侧（`FAR SCREEN-LEFT`）无隔墙自然衔接开放式现代客厅低背模块沙发区；右后方（西墙北段）`1.80m` 敞开门洞连通卧室走廊。`1520×850×750mm` 哑光深炭木斜腿餐桌（`#2B2624`）**严格仅配左右 2 把同色木椅**（左椅退距 `700mm`、右椅退距 `680mm`）。**桌面高区分早餐道具守恒**：`s10 ~ s14` 严格锁定 **3 件套【左：爱弥斯专属纯白陶瓷带柄小牛奶杯 `#F4F6F8` + 中左：藤编面包篮（内置两只牛角包）+ 右：漂泊者专属深炭灰哑光陶瓷咖啡杯 `#3A3F45`】**；`s15` 漂泊者抽卡平放至面包篮右侧后，`s16 ~ s25` 严格锁定 **4 件套【左纯白小牛奶杯 + 中左藤编牛角包篮 + 中右平躺的 `8.56×5.4cm` 拉丝银色门卡 + 右深炭灰咖啡杯】**，**全片严格零花瓶、零绿植、零第 3 把餐椅、零端杯喝水动作**！ |
| **原生音频纯净度红线** | 全片 `sfx_prompt` 与 `emotion` 仅写纯物理环境拟音与人声呼吸（门舌轻扣、电子锁清脆脉冲滴声、衣料摩擦、卡片轻放、轻笑气声），**100% 禁用任何诱发原生背景配乐污染的词汇**（配乐统一由后期混音轨道独立挂载）。 |

---

## 二、角色定妆、厘米级物理尺度锚点与官方唯一左右非对称锁

| 角色 ID | 角色名 | 官方身高 | 常态造型与厘米级物理尺度锚点（`scale_anchors`） | 官方唯一左右非对称锁（以角色自身解剖学左右为准，严禁镜像！） |
| :--- | :--- | :---: | :--- | :--- |
| `aemeath` | **爱弥斯** | **163 cm** | 玫瑰粉长发高马尾（净发顶 `163cm`，高马尾弧顶 `168cm`），金琥珀色四角星芒瞳孔；白蓝金无袖未来感马甲，胸下正中红粉心形宝石配深蓝蝴蝶结与星空飘带；双臂深蓝星空内衬蓝白荷叶袖套 + 发光青环 + 贴合白手套（头顶无多余悬浮光环）。<br>**尺度锁**：直立时 `100cm` 门把手齐纤腰肚脐高，`90cm` 鞋柜低于把手 `10cm`；主卧门西沿黑晶刷卡锁（`106–122cm`，中心 `114cm`）直立时位于胸肋下沿，`s07` 微屈膝猫腰降高 `~9cm`（马尾顶 `159cm`）时正对胸口心形声痕；坐 `45cm` 餐椅时发顶 `126cm`（马尾顶 `131cm`）；与 `178cm` 漂泊者同地面并立时**发顶精准齐平漂泊者眼眉线（真实 `15cm` 半头差）**。 | ① **左太阳穴**（正视镜头时位于画面右侧；`s04` 朝右 3/4 正面时位于远镜头侧，近镜头右太阳穴裸露无发饰）别一枚**青白羽毛小发夹**；<br>② 高马尾**左侧**配**发光青白羽翼饰与淡青半透明丝带**；<br>③ 胸口上方正中为**发光青蓝色心形声痕**；<br>④ 马甲**左胸杯**饰有**金色四角星徽**。 |
| `rover` | **男漂泊者** | **178 cm** | 微乱黑短发 + 后颈一束细长黑低马尾，深邃金琥珀眼；黑炭色短款机能夹克（双袖卷至小臂），内搭浅灰半高领金边打底衫。<br>**尺度锁**：距 `210cm` 门洞顶余 `32cm`；直立时 `100cm` 门把手位于胯骨/腰带扣高度，`75cm` 餐桌位于大腿上段；坐 `45cm` 餐椅时坐姿发顶 `136cm`（匹配 `C09` `1.19m` 坐姿视高）。 | ① **严格仅解剖学左小臂/左腕缠白色绷带 + 黑色机能手套**；<br>② **解剖学右小臂卷袖裸露健康皮肤、严格零白色绷带 + 黑色机能手套**（严禁右手缠绷带或双手缠绷带！）；<br>③ **胸前正中**垂挂**金色长方形铭牌吊坠（Dog-tag）**；<br>④ **双耳**佩戴小黑耳钉。 |
| `lynae` | **琳奈** | **165 cm** | 香槟白金色长发挑染薄荷绿发尾，紫蓝渐变亮眼；白衬衫 + 黑颈环 + 黑束腰短裙，外披宽大露肩白/薄荷绿幻彩全息潮牌外套；随身嘴吹粉色泡泡糖、手拎**涂鸦贴纸幻彩迷你手提袋**。<br>**尺度锁**：距 `210cm` 门顶余 `45cm`，与 `163cm` 爱弥斯身高几乎齐平（仅高 `2cm`），站立时 `100cm` 黄铜执手齐平腰部。 | ① **左太阳穴**别一枚**小银骷髅发夹**；<br>② **左耳**戴**发光青色四角星吊坠耳环 + 两枚小黑耳骨环**；<br>③ **左侧**编有一束细长小辫。 |

---

## 三、三角色原版中配（CV）声线、情绪弧光与称呼规范指导

1. **爱弥斯（`aemeath`｜对标官方中配 CV：王雅欣｜共 9 句台词：`s04, s06, s07, s09, s11, s13, s16, s19, s23`）**
   - **声线质感**：清甜脆亮、元气灵动的少女中音，咬字轻盈有弹性，尾音自带俏皮上扬的小钩子与轻科幻中二少女梗。
   - **本集情绪弧光**：Act 1 玄关接卡时压低嗓音雀跃偷笑（`s04, s06`）→ Act 2 主卧门外猫腰刷卡时得意念出中二口令“雪绒破门协议启动”（`s07`），被抓现行瞬间结巴破音、强装正经嘴硬狡辩“检测门锁固件”（`s09`），转入餐桌被盯到破功后干脆小狐狸般得意亮底牌（`s11, s13`）→ Act 3 门卡被没收瞬间鼓腮委屈抗议（`s16`），被贴耳反杀后先微磕巴半拍再满眼星光急切防反悔（`s19`）→ Act 4 一气呵成挽臂贴肩后拖长甜糯尾音狡黠反将（`s23`）。
   - **称呼红线**：依 [lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md#L52-L55) 直呼「你」或「琳奈」/「漂泊者」，严禁“哥哥/老公/学长/亲爱的”等任何 OOC 称呼。

2. **男漂泊者（`rover`｜对标官方中配 CV：马洋｜共 6 句台词：`s08, s12, s15, s18, s22, s24`）**
   - **声线质感**：温润沉稳、磁性克制的青年低中音，吐字干净从容，情绪永远收三分、暖七分。
   - **本集情绪弧光**：Act 2 从阳光餐厅迈入走廊抓包时波澜不惊、明知故问的淡淡冷幽默（`s08`），餐桌对坐顺水推舟看她演戏（`s12`）→ Act 3 绕桌抽卡揉头时温柔笃定的掌控感（`s15`），俯身贴耳反问时压低半度气声、纵容与苏感拉满（`s18`）→ Act 4 被挽紧右臂后一本正经立同被规矩（`s22`），最后无奈失笑温声催吃早餐兜底（`s24`）。
   - **称呼红线**：自然以「你」对话（「小爱」为漂泊者对爱弥斯的专属昵称），不油腻、不霸总腔、严禁“老婆/宝贝/小傻瓜”等 OOC 词汇。

3. **琳奈（`lynae`｜对标官方中配 CV：朱婧｜共 3 句台词：`s01, s02, s05`）**
   - **声线质感**：爽朗利落、带街头潮酷辣妹劲儿的清亮少女中高音，语速明快干脆，促狭调侃感十足。
   - **本集情绪弧光**：Act 1 清晨跑腿送装备的义气神助攻，在门外独立候梯凹厅隔着 `35cm` 外开门缝压低嗓门报喜炫装备（`s01, s02`），听见屋里动静立刻潇洒眨眼、顺手轻推外开门扇替好友带门撤退（`s05`）。
   - **称呼红线**：严格遵守 [lore_bible.md](file:///D:/Flow/templates/wuwa_aemeath_demo/lore_bible.md#L55) 标准称呼表——**直呼好友全名「爱弥斯」、提男主直呼「漂泊者」**（严禁混用漂泊者专属昵称「小爱」）。

---

## 四、四幕戏剧结构、10 机位三维参数与 25 镜唯一归属总表

### 4.1 四幕戏剧结构与时长账本

| 幕次 | 镜号范围 | 正式场景 ID | 原始时长 | 核心戏剧动作、门向与空间/反瞬移控制点 |
| :--- | :---: | :--- | :---: | :--- |
| **Act 1<br>外援玄关送卡** | `s01 ~ s06`<br>（6 镜） | `apt_foyer` | **28.2s** | 爱弥斯在门内握黄铜执手**向北外推开 `35cm` 门缝**（零挡脸零撞膝），门外独立候梯厅的琳奈掏出 `8.56×5.4cm` 银色万能门卡从门缝递入；听见屋内动静后琳奈从门外**顺手轻推外开门扇带合落锁**撤退，爱弥斯转身潜向内部走廊（`#8E99A4` 高反射墙承接南横厅漫射晨光，关门后依然明亮；**全程零刷入户门动作**）。 |
| **Act 2<br>主卧刷锁抓包<br>& 餐桌亮底牌** | `s07 ~ s09`（3 镜）<br>+ `s10 ~ s13`（4 镜） | `apt_corridor`<br>↓ 叠化 ↓<br>`apt_dining` | **33.5s**<br>（`14.3s + 19.2s`） | `s07`（`C06`）叠化入走廊主卧门西沿黑晶锁近景，爱弥斯猫腰朝右递卡触发青蓝扫描环并中二启动“雪绒破门协议”→ `s08`（`C05` 37° 跨轴中景）漂泊者自餐厅门洞入廊抓包发问 → `s09`（`C04` 长廊全景）爱弥斯受惊半回头慌忙背手藏卡、结巴狡辩“检测门锁固件”→ `s10` 叠化入 `7.24m` 开放大横厅餐桌，爱弥斯被盯到坐立难安破功坏笑，随即亮出王牌门卡（保留金句 #1 ~ #3）。 |
| **Act 3<br>温柔缴械与<br>贴耳反杀** | `s14 ~ s19`<br>（6 镜） | `apt_dining` | **29.0s** | `s14` 漂泊者推右椅起身，沿餐桌**靠窗南侧（桌后）**绕行停于左椅旁（零穿桌、不提前触卡）→ `s15`（`chain←s14`）近桌面侧白绷带左手抽卡平放至面包篮右侧、靠椅背侧裸肤右手轻揉发顶（双臂零交叉）→ `s16` 爱弥斯鼓腮喊失眠（右下前景露面包篮+平躺银卡）→ `s17` 撑桌俯身拉平视高 → `s18` 齐平贴耳反问绝杀 → `s19` 脸红星瞳防反悔（保留金句 #4 ~ #7）。 |
| **Act 4<br>轻快起身与<br>挽臂反将** | `s20 ~ s25`<br>（6 镜） | `apt_dining` | **29.3s** | 收紧慢动作拖沓感：`s20`（`4.3s`）爱弥斯轻快撑桌推椅起身站到餐桌南侧落地窗前 → `s21`（`4.3s`，`chain←s20`，硬门 `0` 台词）一气呵成跨半步挽紧漂泊者内侧无绷带右臂甜笑贴肩 → `s22`（`chain←s21`）漂泊者垂眸立同盖一被规矩 → `s23` 歪头狡黠反将 → `s24` 抬外侧白绷带左手虚点鼻尖催吃早餐 → `s25`（硬门 `0` 台词）桌面双杯+面包篮+被遗忘银卡晨光全景余韵（保留金句 #8 ~ #9）。 |
| **全片合计** | **`s01 ~ s25`（25 镜）** | **三大同宅 `#8E99A4` 纯自然光空间** | **`120.0s`** | 跨空间短叠化 2 处（`s07` `0.45s`、`s10` `0.45s`），时间线成片净长 **`119.1s`**；18 句对白 + 7 处高含金量动作留白。 |

### 4.2 10 台摄影机（`C01 ~ C10`）空间坐标与 25 镜唯一归属锁定表

| 机位编号 | 场景 ID : `scene_angle` | 三维坐标 `(x, y, z)` mm | 朝向 `aim` / 俯仰 `pitch` / 焦段 | 唯一绑定镜号（共 25 镜，废弃锁面旧机位已清零） |
| :---: | :--- | :---: | :---: | :--- |
| **`C01`** | `apt_foyer : entry_wide` | `(8280, 5520, 1260)` | `269.0°` / `-3.2°` / `24mm` | **`s01, s06`**（2 镜） |
| **`C02`** | `apt_foyer : door_threshold` | `(7900, 3780, 1360)` | `278.0°` / `-2.5°` / `30mm` | **`s02, s03, s05`**（3 镜 · 含 `s03` 门缝手部交接特写） |
| **`C03`** | `apt_foyer : entry_reverse` | `(8940, 2920, 1390)` | `155.0°` / `-2.5°` / `24mm` | **`s04`**（1 镜） |
| **`C04`** | `apt_corridor : corridor_wide` | `(4240, 3040, 1360)` | `80.0°` / `-5.7°` / `24mm` | **`s09`**（1 镜） |
| **`C05`** | `apt_corridor : corridor_medium` | `(3760, 4580, 1450)` | `43.0°` / `-3.0°` / `28mm` | **`s08`**（1 镜 · 37° 跨轴斜侧防跳切） |
| **`C06`** | `apt_corridor : bedroom_lock_close` | `(4380, 4380, 1330)` | `103.0°` / `-2.0°` / `35mm` | **`s07`**（1 镜） |
| **`C07`** | `apt_dining : master_wide` | `(6880, 4240, 1420)` | `90.0°` / `-6.0°` / `24mm` | **`s10, s14, s15, s17, s25`**（5 镜 · 全宅母本锚点） |
| **`C08`** | `apt_dining : angle_left_seat` | `(7540, 4860, 1180)` | `95.5°` / `-5.5°` / `35mm` | **`s11, s13, s16, s18, s19`**（5 镜 · 坐姿视高 `1.18m`） |
| **`C09`** | `apt_dining : angle_right_side` | `(7200, 6020, 1190)` | `151.0°` / `-5.5°` / `38mm` | **`s12`**（**仅此 1 镜！** 坐姿视高 `1.19m` 朝西实墙反打） |
| **`C10`** | `apt_dining : window_standing_medium` | `(6900, 4720, 1420)` | `90.0°` / `-5.5°` / `32mm` | **`s20, s21, s22, s23, s24`**（5 镜 · 窗前站立中近景） |

---

## 五、25 镜机位、时长、转场、尾帧链与 18 句对白公式硬门自检总表

> **硬门校验公式**：
> - 单镜时长区间：`4.2s <= target_duration <= 5.5s`（全片实测分布 **`4.3s ~ 5.5s`**）；25 镜原始总和 = **`120.0s`**；
> - 台词字数硬门：单句纯汉字数 **`6 ~ 14` 字**，含标点总字数 **`<= 16` 字**，单镜发声人数 **`<= 1` 人**；
> - 台词时长公式：`最低要求时长 = 纯汉字数 / 4.5 + 1.50s`（优选基准 `>= 纯汉字数 / 4.5 + 1.80s`），以下全片 **18 句对白**实际表演余量全部精准落在 **`+1.93s ~ +3.14s`**（100% 满足 `>= +1.80s` 优选线，同时消除了尾端呆滞与默片冷场）；
> - 留白硬门：`s21`（挽臂贴肩）与 `s25`（全景余韵）严格保持 **`0` 台词**。

| 镜号 | 幕次 | 场景 ID | 机位 (`C# : scene_angle`) | 景别 (`shot_size`) | 转场 (`transition_in`) | 尾帧链 (`chain`) | 目标时长 (`s`) | 发声角色 | 台词正文（9 句经典金句加粗标注） | 纯汉字 (`6~14`) | 总字数 (`<=16`) | 语音耗时 (`字/4.5`) | 优选线 (`+1.8s`) | 实际余量 (`>=1.8s`) | 结论 |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `s01` | Act 1 | `apt_foyer` | `C01 : entry_wide` | `wide` | `fade_black` (0.40s) | `false` | **4.8** | `lynae` | 爱弥斯，你要的外援送到啦！ | 11 | 13 | 2.44s | 4.24s | **+2.36s** | PASS |
| `s02` | Act 1 | `apt_foyer` | `C02 : door_threshold` | `medium` | `cut` | `false` | **4.8** | `lynae` | 星炬特改门卡，专破卧室锁！ | 11 | 13 | 2.44s | 4.24s | **+2.36s** | PASS |
| `s03` | Act 1 | `apt_foyer` | `C02 : door_threshold` | `close_up` | `cut` | `false` | **4.3** | — | *（无台词 · 外开 35cm 门缝双手交接银卡特写）* | 0 | 0 | — | — | 纯动作留白 | PASS |
| `s04` | Act 1 | `apt_foyer` | `C03 : entry_reverse` | `medium` | `cut` | `false` | **4.8** | `aemeath` | 太好啦！琳奈你真是救星！ | 10 | 12 | 2.22s | 4.02s | **+2.58s** | PASS |
| `s05` | Act 1 | `apt_foyer` | `C02 : door_threshold` | `medium` | `cut` | `false` | **4.8** | `lynae` | 漂泊者醒了，祝你好运咯！ | 10 | 12 | 2.22s | 4.02s | **+2.58s** | PASS |
| `s06` | Act 1 | `apt_foyer` | `C01 : entry_wide` | `wide` | `cut` | `false` | **4.7** | `aemeath` | 先去他房门偷偷试一下！ | 10 | 11 | 2.22s | 4.02s | **+2.48s** | PASS |
| `s07` | Act 2 | `apt_corridor` | `C06 : bedroom_lock_close` | `medium` | **`dissolve` (0.45s)** | `false` | **4.7** | `aemeath` | 嘿嘿，雪绒破门协议，启动！ | 10 | 13 | 2.22s | 4.02s | **+2.48s** | PASS |
| `s08` | Act 2 | `apt_corridor` | `C05 : corridor_medium` | `medium` | `cut` | `false` | **4.6** | `rover` | 大清早守在我房门口做什么？ | 12 | 13 | 2.67s | 4.47s | **+1.93s** | PASS |
| `s09` | Act 2 | `apt_corridor` | `C04 : corridor_wide` | `wide` | `cut` | `false` | **5.0** | `aemeath` | 没、没什么！我在检测门锁固件！ | 12 | 15 | 2.67s | 4.47s | **+2.33s** | PASS |
| `s10` | Act 2 | `apt_dining` | `C07 : master_wide` | `wide` | **`dissolve` (0.45s)** | `false` | **4.7** | — | *（无台词 · 静搭杯旁盯视 → 心虚飘忽憋不住坏笑）* | 0 | 0 | — | — | 纯动作留白 | PASS |
| `s11` | Act 2 | `apt_dining` | `C08 : angle_left_seat` | `medium` | `cut` | `false` | **4.8** | `aemeath` | **哼哼，今晚你锁门也没用啦** *(金句#1)* | 11 | 12 | 2.44s | 4.24s | **+2.36s** | PASS |
| `s12` | Act 2 | `apt_dining` | `C09 : angle_right_side` | `medium` | `cut` | `false` | **4.6** | `rover` | **哦？琳奈给你准备了什么** *(金句#2)* | 10 | 11 | 2.22s | 4.02s | **+2.38s** | PASS |
| `s13` | Act 2 | `apt_dining` | `C08 : angle_left_seat` | `close_up` | `cut` | `false` | **5.1** | `aemeath` | **特制万能门卡，专门治你锁门！** *(金句#3)* | 12 | 14 | 2.67s | 4.47s | **+2.43s** | PASS |
| `s14` | Act 3 | `apt_dining` | `C07 : master_wide` | `wide` | `cut` | `false` *(链源)* | **4.6** | — | *（无台词 · 绕餐桌靠窗南侧走至左椅旁停步未触卡）* | 0 | 0 | — | — | 纯动作留白 | PASS |
| `s15` | Act 3 | `apt_dining` | `C07 : master_wide` | `wide` | `cut` | **`true` (`←s14`)** | **5.4** | `rover` | **没收了，第三天可不能作弊** *(金句#4)* | 11 | 12 | 2.44s | 4.24s | **+2.96s** | PASS |
| `s16` | Act 3 | `apt_dining` | `C08 : angle_left_seat` | `medium` | `cut` | `false` | **4.8** | `aemeath` | **喂！那我今晚又要失眠了！** *(金句#5)* | 10 | 12 | 2.22s | 4.02s | **+2.58s** | PASS |
| `s17` | Act 3 | `apt_dining` | `C07 : master_wide` | `medium` | `cut` | `false` | **4.4** | — | *（无台词 · 左白绷带手撑桌俯身拉平视线高度）* | 0 | 0 | — | — | 纯动作留白 | PASS |
| `s18` | Act 3 | `apt_dining` | `C08 : angle_left_seat` | `close_up` | `cut` | `false` | **4.7** | `rover` | **谁说今晚要锁门了？** *(金句#6)* | 8 | 9 | 1.78s | 3.58s | **+2.92s** | PASS |
| `s19` | Act 3 | `apt_dining` | `C08 : angle_left_seat` | `close_up` | `cut` | `false` | **5.1** | `aemeath` | **真、真的吗？！你不许反悔哦！** *(金句#7)* | 10 | 14 | 2.22s | 4.02s | **+2.88s** | PASS |
| `s20` | Act 4 | `apt_dining` | `C10 : window_standing_medium` | `medium` | `cut` | `false` *(链源)* | **4.3** | — | *（无台词 · 轻快撑桌推椅起身站至窗前未挽臂）* | 0 | 0 | — | — | 纯动作留白 | PASS |
| `s21` | Act 4 | `apt_dining` | `C10 : window_standing_medium` | `medium` | `cut` | **`true` (`←s20`)** | **4.3** | — | *（硬门留白 0 台词 · 一气呵成挽紧右臂甜笑贴肩）* | 0 | 0 | — | — | **硬门 0 台词** | PASS |
| `s22` | Act 4 | `apt_dining` | `C10 : window_standing_medium` | `medium` | `cut` | **`true` (`←s21`)** | **5.5** | `rover` | **不过只准盖同一条被子，不许乱动** *(金句#8)* | 14 | 15 | 3.11s | 4.91s | **+2.39s** | PASS |
| `s23` | Act 4 | `apt_dining` | `C10 : window_standing_medium` | `close_up` | `cut` | `false` | **4.7** | `aemeath` | **那我可不保证哦～** *(金句#9)* | 7 | 8 | 1.56s | 3.36s | **+3.14s** | PASS |
| `s24` | Act 4 | `apt_dining` | `C10 : window_standing_medium` | `close_up` | `cut` | `false` | **5.0** | `rover` | 拿你没办法，先吃早餐吧 | 10 | 11 | 2.22s | 4.02s | **+2.78s** | PASS |
| `s25` | Act 4 | `apt_dining` | `C07 : master_wide` | `wide` | `cut` | `false` | **5.5** | — | *（硬门留白 0 台词 · 双杯+面包篮+平躺银卡晨光全景）* | 0 | 0 | — | — | **硬门 0 台词** | PASS |

---

## 六、逐镜文学与可执行分镜定稿剧本（`s01 ~ s25`）

---

### 第一幕（Act 1）：外援玄关送卡（`s01 ~ s06`｜共 28.2s）

> **【第一幕场头硬锁 · 正式场景 `apt_foyer`（北侧入户玄关｜建面 `97.87㎡` / 套内净 `80.57㎡` 同宅空间 1）】**  
> - **同宅浅冷雾灰硬装与纯自然光基调**：日 · 清晨 `07:30–08:30` 内景。玄关净尺寸 `1.60m × 1.44m`（`2.30㎡`，平顶净高 `280cm`），**全屋统一超哑光高级浅冷雾灰微肌理墙面（`#8E99A4`，受光 `#A2ACB6`、暗部 `#727D88`，`LRV ≈ 32%`）+ `800×800mm` 哑光冷雾灰岩板砖通铺（`#98A1AA`）+ `60mm` 深炭黑金属踢脚线（`#22262A`）**；南口 `Y=3.96m` 无隔墙直通 `7.24m` 南向阳光大横厅（承接 `5800K` 清冽晨光漫反射 `-0.45 EV`）与西侧明厨玻璃推拉门北天光补光，`s01~s05` 叠加外开门缝透入的 `6000K` 独立候梯厅柔和冷白微光；**全屋筒灯、吸顶灯、暗藏灯带 100% 断电关闭，西/东两侧均为满高无窗实墙（严格零室内高气窗！）**。  
> - **外开入户防盗门与人体工学硬锁**：画面右侧（`SCREEN-RIGHT`）为 `960×2100mm` 深胡桃木竖纹重型防盗门（`#3A2A22`）——**东侧外框合页 `(8960, 2280)`、向北外开**入 `1.60m × 2.28m` 独立公共候梯凹厅！门内西沿（画面左沿）装竖向长条黑晶智能锁（暗态待机）与 **`100cm` 腰高拉丝黄铜执手**；外推 `24.5°` 打开 **`35cm` 净门缝**时，门扇位于门外侧，玄关内部 **100% 零占空、零门板挡脸、零撞膝**！画面左侧（`SCREEN-LEFT`）靠西实墙立 `1200×350×900mm` 极简深胡桃木矮鞋柜（台面 100% 净空）。**生活常识铁律：琳奈全程站在门外独立候梯厅递卡并顺手推合外开门扇，爱弥斯绝不在入户防盗门上测试或刷卡！**

#### `s01`｜玄关接头暗号·向外轻推门缝
- **幕次 / 时长 / 转场**：Act 1 ｜ `target_duration: 4.8s` ｜ `transition_in: fade_black (0.40s)` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_foyer` ｜ `scene_angle: entry_wide`（`C01` · `(8.28m, 5.52m, z=1.26m)` · `24mm` 微俯 `-3.2°`）｜ `shot_size: wide` ｜ `continuity_refs: []`（玄关广角母镜锚点）
- **出场角色**：`["aemeath", "lynae"]`
- **180° 轴线与站位锁（`blocking_axis`）**：摄影机固定于玄关南侧朝正北拍摄全身全景（`210cm` 门顶 `y=9.5%` 与门槛 `#98A1AA` 岩板地砖 `y=92.2%` 完整落入 `2.05:1` 安全框）。左侧（`SCREEN-LEFT`）无窗浅冷雾灰实墙前立 `90cm` 高净空深胡桃木矮鞋柜；中左侧玄关门内，爱弥斯（`aemeath`，`163cm`，`3/4` 背侧朝右面向门口，高马尾左侧发光青白羽翼饰与淡青丝带清晰，门扇左沿 `100cm` 黄铜执手精准齐平她纤腰高度）右手握住室内拉丝黄铜执手，**向门外（向北）轻轻推开一道干净的 `35cm` 门缝**；右侧门外明亮的独立公共候梯凹厅 `(8.18m, 2.22m)` 处，琳奈（`lynae`，`165cm`，零门板遮挡正朝门缝探身望向门内：人物左太阳穴小银骷髅发夹、左耳发光青色四角星吊坠耳环与左侧细辫清晰位于近镜头偏右侧）左手拎着涂鸦贴纸幻彩迷你手提袋，促狭挑眉打招呼。
- **道具与姿态连贯锁（`prop_state`）**：入户防盗门向北外推半开 `35cm`（`24.5°`）；琳奈左手拎涂鸦贴纸幻彩迷你手提袋、嘴嚼粉色泡泡糖（万能门卡尚在袋内）；鞋柜台面全空，室内顶灯 100% 关闭。
- **文学画面与动作表演**：清晨 `5800K` 自然漫射光清透地铺在 `#8E99A4` 浅冷雾灰墙面与冷雾灰岩板地砖上。爱弥斯握住腰际黄铜执手向外轻推开一道 `35cm` 门缝，门外候梯厅里的琳奈立刻像特工接头似的探出半张潮酷笑脸，朝屋里的爱弥斯俏皮眨眼报喜；爱弥斯眼睛一亮，赶紧示意她压低声音。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Wide establishing shot inside modern minimalist apartment foyer (`apt_foyer`, `24mm` lens, `-3.2 deg` tilt, `#8E99A4` matte light cool mist-grey windowless walls with ZERO upper transom windows, `#98A1AA` cool mist-grey porcelain floor tiles, `60mm` `#22262A` charcoal-black baseboard, ALL ceiling downlights strictly OFF, lit by natural south-hall morning bounce light): neat `90cm` empty dark-walnut shoe cabinet on `SCREEN-LEFT`; `163cm` Aemeath standing inside foyer gripping the `100cm` waist-high brushed brass handle on the left edge of the `210cm` heavy dark walnut security front door pushed OUTWARD ajar by a clean `35cm` gap on `SCREEN-RIGHT`; unobstructed through the doorway gap in the `6000K` exterior elevator hall stands `165cm` Lynae (silver skull clip on her left temple, glowing cyan star earring on her left ear, graffiti holographic mini handbag in her left hand) leaning in with a cheeky grin.
  - *Video Motion*：Standing inside the foyer, Aemeath gently pushes the heavy outward-opening dark walnut front door outward ajar by `35cm` at waist-high brass handle level; unobstructed in the exterior hall, Lynae leans cheerfully toward the doorway gap with a conspiratorial grin and speaks in a brisk hushed voice while Aemeath perks up excitedly.
- **台词与原生音效**：
  - `speaker`: `lynae`
  - `text`: `「爱弥斯，你要的外援送到啦！」`（纯汉字 11 字｜含标点 13 字｜余量 +2.36s）
  - `emotion`: `whispering with a brisk, cheeky streetwise grin, upbeat low-voiced conspiratorial energy`
  - `sfx_prompt`: `soft metallic click of heavy door latch releasing, quiet outward push of security door hinge, faint jacket rustle in still morning hallway`

#### `s02`｜掏出秘密武器·银色万能门卡
- **幕次 / 时长 / 转场**：Act 1 ｜ `target_duration: 4.8s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_foyer` ｜ `scene_angle: door_threshold`（`C02` · `(7.90m, 3.78m, z=1.36m)` · `30mm` 直穿 `35cm` 外开门缝）｜ `shot_size: medium` ｜ `continuity_refs: ["s01"]`
- **出场角色**：`["aemeath", "lynae"]`
- **180° 轴线与站位锁（`blocking_axis`）**：玄关内侧朝北偏东直穿外开 `35cm` 门缝过肩中近景（零门板遮挡！）。画面左前景虚化带出浅冷雾灰西门框与爱弥斯右肩玫瑰粉发丝边缘；画面中右侧畅通无阻的门缝开口处（外推的深胡桃木门扇退在门外右侧，`100cm` 黄铜执手位于下沿 `y=85%`），门外候梯厅的琳奈（`165cm`，`3/4` 正面朝左面向爱弥斯：人物左太阳穴小银骷髅发夹、左耳发光青色四角星吊坠耳环+两枚小黑耳骨环、左侧细辫严格位于近镜头偏右侧，绝不镜像）左手拎着涂鸦贴纸幻彩迷你手提袋，右手双指从袋口夹出一张泛着细微冷青科技边框光泽的标准信用卡尺寸（`8.56×5.4cm`）拉丝银色特制万能门卡。
- **道具与姿态连贯锁（`prop_state`）**：琳奈嚼着粉色泡泡糖，右手双指从涂鸦贴纸幻彩迷你手提袋抽出 `8.56×5.4cm` 拉丝银色特制万能门卡在门缝正中展示；入户门保持向北外开 `35cm`。
- **文学画面与动作表演**：隔着外推敞开的 `35cm` 门缝，琳奈吹出一小颗粉色泡泡糖又利落收进嘴里，右手食指与中指潇洒一夹，从涂鸦贴纸幻彩迷你手提袋里抽出一张流转着冷青微光的银色特制万能电子门卡，在爱弥斯眼前得意地晃了晃，直白点明这是专破卧室门锁的秘密武器。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Over-the-shoulder medium close-up (`door_threshold`, `30mm` lens, ALL interior foyer lights OFF) looking from inside the `#8E99A4` light cool mist-grey foyer straight through the unobstructed `35cm` OUTWARD-OPENED dark walnut doorway gap (Aemeath's rose-pink hair edge on far `SCREEN-LEFT`, `100cm` brushed brass handle at lower-center `y=85%`): in the `6000K` exterior elevator lobby stands `165cm` Lynae (`x=53.2%`, tiny silver skull clip strictly on her left temple, glowing cyan four-point star dangle earring on her left ear, tiny pink bubble gum, graffiti holographic mini tote bag in left hand) holding up a credit-card-sized (`8.56x5.4cm`) brushed silver electronic master keycard with faint cyan edge glow in her right hand.
  - *Video Motion*：Lynae pops her tiny pink bubble gum back in, pulls the sleek `8.56x5.4cm` silver glowing-edge master keycard out of her graffiti holographic mini handbag with two fingers, and wiggles it proudly in the unobstructed doorway gap toward Aemeath while speaking in a crisp hushed tease.
- **台词与原生音效**：
  - `speaker`: `lynae`
  - `text`: `「星炬特改门卡，专破卧室锁！」`（纯汉字 11 字｜含标点 13 字｜余量 +2.36s）
  - `emotion`: `proud, snappy playful teasing tone, crisp confident gyaru delivery kept hushed`
  - `sfx_prompt`: `tiny pop of bubble gum, crisp slide of sleek metal-plastic keycard pulled from mini bag`

#### `s03`｜外开门缝交接·双手如获至宝
- **幕次 / 时长 / 转场**：Act 1 ｜ `target_duration: 4.3s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_foyer` ｜ `scene_angle: door_threshold`（`C02` 同机位推近手部门缝交接特写！）｜ `shot_size: close_up` ｜ `continuity_refs: ["s02"]`
- **出场角色**：`["aemeath", "lynae"]`
- **180° 轴线与站位锁（`blocking_axis`）**：基于 `C02 (door_threshold)` 门缝交接区（`x=51.9%, y=56.6%`）推近的手部道具交接特写（保持左门内、右门外轴线不变）。画面右侧门外琳奈的右手将 `8.56×5.4cm` 拉丝银色发光特制万能门卡穿过 `35cm` 外开门缝递入；画面左侧门内爱弥斯戴着贴合白手套、腕配发光青环与深蓝星空荷叶袖口的双手郑重捧住门卡接过；下方背景外推门扇西沿的拉丝黄铜执手呈浅景深虚化（**严禁将门卡靠近或贴向入户防盗门锁面板！**）。
- **道具与姿态连贯锁（`prop_state`）**：`8.56×5.4cm` 拉丝银色特制万能门卡由右侧琳奈右手平稳移交至左侧爱弥斯白手套双手中；入户门黑晶锁全程暗态未被触碰。
- **文学画面与动作表演**：近景特写紧扣外开的 `35cm` 门缝。那张泛着细腻冷青边缘微光的银色特制万能门卡穿过门槛上方，稳稳落进爱弥斯戴着白手套的双掌之间；爱弥斯纤细的指尖如获至宝般轻轻拢住卡片两侧收向怀里。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Tight close-up framed on the `door_threshold` hand-off zone across the `35cm` outward-opened dark walnut doorway gap (ALL foyer lights OFF, crisp morning bounce light): Lynae's right hand from `SCREEN-RIGHT` passes the credit-card-sized (`8.56x5.4cm`) brushed silver electronic master keycard with subtle cyan edge glow into Aemeath's white-gloved hands with glowing cyan wrist rings and starry ruffled cuffs on `SCREEN-LEFT`; brushed brass door lever softly blurred below, card held strictly in mid-air between hands and NEVER touching the front door lock.
  - *Video Motion*：Lynae's fingers smoothly hand the sleek silver keycard across the open doorway threshold into both of Aemeath's white-gloved hands; Aemeath cradles the card preciously and draws it gently inward toward herself, zero dialogue.
- **台词与原生音效**：
  - *（无台词 · `0` 发声）*
  - `sfx_prompt`: `light crisp slide of sleek metal-plastic keycard passing into soft white gloves, subtle ruffled cuff fabric movement`

#### `s04`｜捧卡贴胸欢呼·夸赞救星外援
- **幕次 / 时长 / 转场**：Act 1 ｜ `target_duration: 4.8s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_foyer` ｜ `scene_angle: entry_reverse`（`C03` · `(8.94m, 2.92m, z=1.39m)` · `24mm` 微俯 `-2.5°` 朝西南 `155°`）｜ `shot_size: medium` ｜ `continuity_refs: ["s01"]`（严守相机包含树：由 `s01` 广角母镜锚定中近景）
- **出场角色**：`["aemeath"]`
- **180° 轴线与非对称面部严锁（`blocking_axis`）**：玄关门合页侧朝西南方向反打中近景。远左侧（`FAR SCREEN-LEFT`, `x=0%~30%`）真实打通敞向南向阳光大横厅的明亮过道（洒入 `5800K` 自然晨光与 `#98A1AA` 冷雾灰岩板地砖）；中右后方为无任何高气窗的 `#8E99A4` 浅冷雾灰满高西实墙，画面下沿清晰露出 `90cm` 高净空深胡桃木矮鞋柜台面（`y=91.5%`）。爱弥斯（`aemeath`，`163cm`，高马尾弧顶稳居 `y=12.9%` 零削顶）站立于 **`SCREEN-LEFT-CENTER`（画面中偏左 `x=45.9%`）**，呈 `3/4` 正面朝右望向门缝外的琳奈（留足右侧视线空间）——**解剖学非对称严锁**：**朝向近镜头侧的右太阳穴干净裸露无发夹，青白羽毛小发夹严格别在远镜头侧（偏右轮廓侧）的左太阳穴上**，发光青白羽翼饰位于高马尾远端左侧，胸口正中发光青蓝心形声痕、马甲左胸杯金色四角星徽清晰无镜像。
- **道具与姿态连贯锁（`prop_state`）**：爱弥斯白手套双手捧着 `8.56×5.4cm` 银色万能门卡贴在胸前心形声痕下方（`y=63.2%`）；室内所有灯具 100% 关闭。
- **文学画面与动作表演**：爱弥斯站在玄关中偏左的晨光漫射里，把银色万能门卡宝贝似的捂在胸口，金琥珀色四角星芒大眼弯成亮晶晶的月牙，压着嗓子冲门外的琳奈感激又雀跃地欢呼。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Medium close-up reverse angle (`entry_reverse`, `24mm` lens, `-2.5 deg` tilt, `#8E99A4` light cool mist-grey walls with ZERO upper transom window, ALL ceiling lights OFF): open sunlit south dining hall passage on `FAR SCREEN-LEFT` spilling `5800K` morning bounce light across `#98A1AA` porcelain floor tiles, clean empty top of the `90cm` dark-walnut shoe cabinet visible at lower-center/right (`y=91.5%`); standing in `SCREEN-LEFT-CENTER` (`x=45.9%`, high ponytail crown safely inside frame at `y=12.9%`) in `3/4` front-right view looking right toward the doorway is `163cm` Aemeath (`bare right temple facing camera, cyan-white feathered clip strictly on far-side left temple`, glowing wing ornament on far-left side of high ponytail, cyan heart mark centered on chest, gold star emblem on left bodice cup), holding the sleek silver keycard against her chest with both white-gloved hands.
  - *Video Motion*：Standing in `SCREEN-LEFT-CENTER`, Aemeath cradles the silver keycard close to her chest with a beaming, mischievous smile and whispers her sparkling thanks toward the doorway on `SCREEN-RIGHT`, ponytail ribbons swaying lightly.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「太好啦！琳奈你真是救星！」`（纯汉字 10 字｜含标点 12 字｜余量 +2.58s）
  - `emotion`: `hushed, sparkling joyful girl whisper brimming with mischievous excitement`
  - `sfx_prompt`: `soft gloved fingers tapping sleek keycard edge, light joyful breath`

#### `s05`｜屋内传来动静·轻推外开门撤退
- **幕次 / 时长 / 转场**：Act 1 ｜ `target_duration: 4.8s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_foyer` ｜ `scene_angle: door_threshold`（`C02` · `30mm`）｜ `shot_size: medium` ｜ `continuity_refs: ["s02"]`
- **出场角色**：`["aemeath", "lynae"]`
- **180° 轴线与站位锁（`blocking_axis`）**：同 `s02` 玄关朝外开 `35cm` 门缝过肩中近景。左前景爱弥斯闻声微缩肩膀将门卡护在胸前；中右侧门外独立候梯厅的琳奈（`165cm`，左太阳穴小银骷髅发夹、左耳发光青色四角星吊坠耳环、左手拎涂鸦贴纸幻彩迷你手提袋）耳朵微动听见屋内深处动静，促狭眨了眨眼，**右手扶住向外敞开的深胡桃木门扇外侧把手，顺势向前（朝南门框方向）轻推外开门扇替她带合防盗门**（100% 契合外开门物理推合方向！）。
- **道具与姿态连贯锁（`prop_state`）**：银色门卡已在爱弥斯手中；琳奈左手拎涂鸦贴纸幻彩迷你手提袋，右手从门外顺手轻推外开门扇向门框闭合。
- **文学画面与动作表演**：屋里餐厅方向隐约传来一声哑光陶瓷咖啡杯落桌的轻响。爱弥斯做贼心虚地一缩脖子；门外候梯厅的琳奈立刻心领神会地挑眉眨眼，留下一句俏皮祝福，顺手握住外开门扇轻轻往前一推替她带上门撤退。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Medium close-up looking through the `35cm` outward-opened dark walnut front doorway (`door_threshold`, `30mm` lens, ALL interior foyer lights OFF): Aemeath's shoulder in left foreground tensing slightly; outside in the `6000K` elevator lobby, `165cm` Lynae (silver skull clip on left temple, glowing cyan star earring on left ear, graffiti holographic mini handbag on left wrist) winks playfully with her right hand resting on the outward-opened door leaf exterior handle ready to push the door shut into its frame.
  - *Video Motion*：Hearing a faint ceramic cup sound from deep inside the apartment, Lynae flashes a cheeky knowing wink at Aemeath, speaks a brisk whispered good-luck tease, and smoothly pushes the outward-opening dark walnut door leaf forward from the outside to close it shut.
- **台词与原生音效**：
  - `speaker`: `lynae`
  - `text`: `「漂泊者醒了，祝你好运咯！」`（纯汉字 10 字｜含标点 12 字｜余量 +2.58s）
  - `emotion`: `breezy, teasing low whisper with a playful wink before slipping away`
  - `sfx_prompt`: `faint distant ceramic mug set down inside apartment, soft streetwear jacket rustle, smooth outward-hinged door leaf beginning to swing shut`

#### `s06`｜外开门带合落锁·明亮玄关转身潜行
- **幕次 / 时长 / 转场**：Act 1 ｜ `target_duration: 4.7s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_foyer` ｜ `scene_angle: entry_wide`（`C01` · `24mm`）｜ `shot_size: wide` ｜ `continuity_refs: ["s01"]`（严守相机包含树：`wide -> wide`）
- **出场角色**：`["aemeath"]`
- **180° 轴线与高漫反射防黑洞锁（`blocking_axis`）**：同 `s01` 玄关全景主机位。右侧 `210cm` 深胡桃木入户防盗门已被琳奈从门外轻推闭合落锁（门内西沿 `100cm` 黄铜执手与暗态黑晶锁完全闲置，**爱弥斯站在离门一步远的玄关中左侧，双手捧银卡绝不触碰入户门锁！**）；得益于南侧无隔墙 `7.24m` 大横厅涌入的 `5800K` 自然晨光与 `#8E99A4` 浅冷雾灰高漫反射墙面（`-0.45 EV`），关门后的玄关依然清透明亮（**严禁顶灯亮起或侧墙出现假高气窗**）。爱弥斯由面朝右转为面朝左南方向（`3/4` 侧面朝向镜头偏左：近镜头侧左太阳穴青白羽毛发夹与高马尾左侧羽翼饰清晰），踮起脚尖猫步朝左前方内部卧室走廊潜去。
- **道具与姿态连贯锁（`prop_state`）**：入户防盗门完全闭合落锁；爱弥斯双手捏着银色万能门卡向画面左前方内部走廊潜行；`90cm` 鞋柜台面净空，全屋顶灯 100% 关闭。
- **文学画面与动作表演**：“咔哒”一声轻响，外开防盗门严丝合缝合拢落锁，来自南向大横厅的柔和晨光将浅冷雾灰玄关映得清澈通透。爱弥斯低头瞅着掌心泛光的银色门卡，眼珠滴溜一转计上心头，立刻踮着脚尖转身溜向屋里的私密卧室走廊。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Wide shot of the `#8E99A4` light cool mist-grey apartment foyer (`entry_wide`, `24mm` lens, ALL ceiling lights 100% OFF, ZERO side-wall transom windows, cleanly illuminated at `-0.45 EV` by `5800K` morning bounce daylight from the open south hall behind camera): the `210cm` dark walnut front door on `SCREEN-RIGHT` is now cleanly closed (`100cm` brass handle on left edge untouched); `163cm` Aemeath stands a full step away in center-left foyer turning toward `SCREEN-LEFT` (cyan-white feathered hair clip on her near-camera left temple, glowing wing ornament on left side of ponytail), smiling sneakily down at the silver keycard in her white-gloved hands, empty `90cm` shoe cabinet on left, `#98A1AA` porcelain floor tiles below.
  - *Video Motion*：With the front door clicked shut behind her on the right without her ever touching the front lock, Aemeath glances mischievously at the silver keycard in her hands, whispers eagerly to herself, and tiptoes lightly toward the interior corridor on `SCREEN-LEFT`.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「先去他房门偷偷试一下！」`（纯汉字 10 字｜含标点 11 字｜余量 +2.48s）
  - `emotion`: `sneaky, playful self-whisper full of eager anticipation`
  - `sfx_prompt`: `quiet muffled latch click of front door closing shut, soft tiptoe footsteps on matte porcelain slab tile`

---

### 第二幕（Act 2）：主卧门外中二破门抓包 + 餐桌破功亮底牌（`s07 ~ s13`｜共 33.5s）

#### 【Act 2 前半（`s07 ~ s09` · 14.3s）场头硬锁 · 正式场景 `apt_corridor`（内部私密卧室直走廊·漂泊者主卧门外）】
> - **同宅浅冷雾灰硬装与纯自然光基调**：日 · 清晨内景。同一套公寓内部私密卧室直走廊（净宽 `1.20m × 净长 3.16m = 3.79㎡`，平顶净高 `280cm`），**100% 延续 `#8E99A4` 浅冷雾灰微肌理哑光墙面 + `#98A1AA` 哑光冷雾灰岩板砖无门槛通铺 + `60mm` `#22262A` 深炭黑金属踢脚线**；**纯粹依靠走廊东墙南段 `1.80m` 无框敞开餐厅门洞斜射入廊的 `5800K` 自然晨光照明（`-0.35 EV`）**，**顶面嵌入式黑杯小筒灯与灯带 100% 断电关闭**。  
> - **主卧门镜像翻转与三维光线追踪透视硬锁**：  
>   1. **严禁玄关混淆**：**严格零鞋柜、零深胡桃木门、零黄铜五金、零多余黑门洞**（爱弥斯北向次卧门与干湿分离明卫位于 `Y < 4.06m` 镜头后方盲区）！  
>   2. **主卧门镜像锁位（零越轴核心）**：走廊南端（`SCREEN-RIGHT`）嵌漂泊者紧闭的 **`860×2100mm` 浅冷鸽灰哑光平板主卧门（`#9EA7B0`）+ `25mm` 深炭黑极窄门套（`#22262A`）**——**东侧合页（面朝南看即门扇左沿）向南内开贴主卧东墙**，**紧凑型黑晶电子刷卡锁（离地 `106–122cm`，中心 `114cm`）与 `100cm` 腰高拉丝哑光银横执手严格装在门扇西沿（面朝南看即门扇右沿 `SCREEN-RIGHT`）**！  
>   3. **光线追踪透视真值**：`C04 (corridor_wide)` 横向严格遵循 **`FAR SCREEN-LEFT`（`x=7.1%`）近处走廊东墙北段两幅黑白几何小画 → `SCREEN-LEFT-CENTER`（`x=26.9%`）远处 `1.80m` 阳光餐厅敞开门洞 → `SCREEN-RIGHT`（`x=52%~72%`）浅冷鸽灰主卧门与右沿（西沿 `x=69.4%`）黑晶锁**；`C05 (corridor_medium)` 37° 跨轴斜侧只拍真实可见的阳光餐厅门洞（露餐椅/桌角与受光西墙）及最右侧主卧门东窄门垛，**绝不编造左后盲区挂画与被西实墙遮挡的南向落地窗**！

#### `s07`｜雪绒破门协议启动·西沿黑晶锁亮青环
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 4.7s` ｜ `transition_in: dissolve (0.45s)`（跨空间短叠化：`apt_foyer → apt_corridor`）｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_corridor` ｜ `scene_angle: bedroom_lock_close`（`C06` · `(4.38m, 4.38m, z=1.33m)` · `35mm` 微俯 `-2.0°` 朝南 `103°`）｜ `shot_size: medium` ｜ `continuity_refs: []`（挂载 `apt_corridor_bedroom_lock_close` 空景底图，不引玄关镜头防带入鞋柜或胡桃木）
- **出场角色**：`["aemeath"]`
- **180° 轴线与猫腰防削头锁（`blocking_axis`）**：主卧门西沿黑晶锁中近景（左人右锁，100% 顺承轴线）。画面中右侧（`SCREEN-RIGHT`）为紧闭的浅冷鸽灰哑光平板主卧门（`#9EA7B0`，配 `25mm` 炭黑极窄门套）的**西侧门沿（右沿 `x=54.1%`）**，上面装有紧凑型黑晶电子刷卡锁（`y=62.1%`，中心离地 `114cm`）与下方的 `100cm` 拉丝哑光银执手（`y=75.4%`）；画面左侧（`SCREEN-LEFT`, `x=36.9%`），爱弥斯（`aemeath`，`163cm`）微微屈膝前倾猫腰（自然降高 `~9cm`，使高马尾弧顶 `159cm` 稳居 `y=13.2%` `2.05:1` 遮幅安全框内，锁面正好对齐她胸口青蓝心形声痕高度），呈 `3/4` 侧面朝右紧盯门锁，戴白手套与发光青环的右手（`x=49.0%, y=62.4%`）捏着 `8.56×5.4cm` 拉丝银色万能门卡凑近至距黑晶锁感应区 `2cm` 处，触发锁面亮起一圈清冽的**青蓝色环形电子扫描微光（80% 亮度，门尚未推开）**！
- **道具与姿态连贯锁（`prop_state`）**：主卧门保持紧闭；银色万能门卡悬近门扇右沿（西沿）黑晶锁 `2cm` 触发青蓝环形扫描光；走廊顶灯 100% 关闭（唯一微光为锁屏青蓝扫描环）。
- **文学画面与动作表演**：画面柔和叠化入浅冷雾灰卧室走廊近景。爱弥斯弓着小身板猫腰凑在漂泊者浅冷鸽灰主卧门前，白手套右手捏着银色万能门卡往门扇右沿的黑晶锁面一贴——锁屏“滴”地亮起一圈科技感十足的青蓝环形扫描微光，她眼睛发亮，压着嗓子得意念出专属中二破门指令！
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Medium close-up (`bedroom_lock_close`, `35mm` lens, `-2.0 deg` tilt, `#8E99A4` light cool mist-grey corridor lit by soft morning daylight from left portal, ALL ceiling lights 100% OFF, strictly ZERO dark walnut wood, ZERO brass hardware, ZERO shoe cabinet): on `SCREEN-RIGHT` (`x=54.1%`) sits the right/west edge of the closed matte cool dove-grey (`#9EA7B0`) flush master bedroom door with `25mm` matte-black frame, brushed matte-silver lever handle at `y=75.4%` (`100cm`), and compact black-glass electronic card-lock panel at `y=62.1%` (`114cm`) lighting up with a crisp cyan-blue circular scanning ring (`80%` glow); on `SCREEN-LEFT` (`x=36.9%`, high ponytail crown safely inside `2.05:1` frame at `y=13.2%`), `163cm` Aemeath crouches slightly forward facing right, holding the `8.56x5.4cm` silver master keycard in her white-gloved right hand (`x=49.0%`) `2cm` from the glowing sensor with a gleaming mischievous grin.
  - *Video Motion*：Crouching slightly on `SCREEN-LEFT`, Aemeath brings the sleek silver keycard within `2cm` of the black-glass lock on the right edge of the dove-grey bedroom door as a crisp cyan-blue circular scan ring illuminates on the panel, whispering her playful sci-fi breach command with sparkling excitement while the door remains closed.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「嘿嘿，雪绒破门协议，启动！」`（纯汉字 10 字｜含标点 13 字｜余量 +2.48s）
  - `emotion`: `playful, hushed chuunibyou sci-fi excitement, sparkling mischievous girl whisper`
  - `sfx_prompt`: `clean futuristic electronic scan beep, subtle digital pulse click, soft rustle of white gloves`

#### `s08`｜37°跨轴入廊·漂泊者冷幽默抓包
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 4.6s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_corridor` ｜ `scene_angle: corridor_medium`（`C05` · `(3.76m, 4.58m, z=1.45m)` · `28mm` 微俯 `-3.0°` 朝东南 `43°`，与 `C04` 形成 **`37°` 跨轴夹角**彻底根除跳切！）｜ `shot_size: medium` ｜ `continuity_refs: []`（挂载 `apt_corridor_corridor_medium` 空景底图）
- **出场角色**：`["rover"]`
- **180° 轴线与光线追踪真实背景锁（`blocking_axis`）**：走廊西侧朝东南餐厅敞开门洞斜拍的腰上中景（`178cm` 漂泊者发顶 `y=10.7%`、腰胯线 `y=85.3%` 稳居安全框）。**背景严格遵守光线追踪真值**：左至中部为 `1.80m` 无框敞开的阳光餐厅门洞（仅露出门洞内深炭木右餐椅/桌角边缘 `x=49.3%` 与斜洒晨光的浅冷雾灰餐厅内墙；**严禁编造镜头左后方盲区的走廊挂画，严禁画出被西实墙物理挡死的南向落地窗玻璃！**），最右缘（`FAR SCREEN-RIGHT`, `x=72.5%`）带出 `160mm` 浅冷雾灰门垛与浅冷鸽灰主卧门左合页框边。男漂泊者（`rover`，`178cm`）从 `SCREEN-LEFT` 餐厅门洞从容迈步入廊停在画面正中（`x=49.7%`），呈 `3/4` 正面朝右前方（西南主卧门前的爱弥斯方向）——**解剖学左右臂严锁**：靠近西北镜头的近侧外臂为**卷袖裸露健康皮肤、严格零白色绷带的解剖学右小臂+黑手套**，朝向画面右侧爱弥斯方向的内侧前臂为**严格缠绕白色绷带的解剖学左小臂+黑手套**，正胸垂挂金色长方形铭牌吊坠，双耳小黑耳钉。
- **道具与姿态连贯锁（`prop_state`）**：漂泊者空手从容入廊停步；全廊与餐厅顶灯 100% 关闭。
- **文学画面与动作表演**：她的破门宣言话音未落，身后敞开的阳光餐厅门洞里已迈出一道修长沉稳的身影。178cm 的漂泊者停在走廊晨光交界处，垂眸看着在自家主卧门前撅着腰忙活的小家伙，眉梢微挑，用波澜不惊的低沉嗓音当场抓包。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Waist-up cross-axis medium shot (`corridor_medium`, `28mm` lens, `-3.0 deg` tilt, `#8E99A4` light cool mist-grey walls, ALL ceiling lights 100% OFF, ZERO shoe cabinet): wide sunlit frameless open dining-room portal spanning left and center revealing a clean glimpse of the dark charcoal-wood dining chair/table corner and diagonal morning light on the mist-grey dining wall inside (**strictly NO fabricated corridor wall prints and NO direct window glass**), solid mist-grey door pier and left hinge-frame edge of the closed dove-grey bedroom door on `FAR SCREEN-RIGHT` (`x=72.5%`); stepping in calmly at center (`x=49.7%`, crown safely at `y=10.7%`) facing `3/4` front-right is `178cm` Male Rover (near-camera anatomical RIGHT forearm has rolled sleeve with bare skin and ZERO white bandage above black glove; forward/inner anatomical LEFT forearm is wrapped in white cloth bandage above black glove; gold rectangular dog-tag centered on chest, black stud earrings).
  - *Video Motion*：Male Rover takes one calm unhurried step from the sunlit dining portal into the corridor and stops steadily, raising an amused eyebrow toward `SCREEN-RIGHT` as he speaks his deadpan morning question in a warm steady baritone.
- **台词与原生音效**：
  - `speaker`: `rover`
  - `text`: `「大清早守在我房门口做什么？」`（纯汉字 12 字｜含标点 13 字｜余量 +1.93s）
  - `emotion`: `calm, deadpan mildly amused morning inquiry, steady unhurried low-mid baritone`
  - `sfx_prompt`: `calm steady footsteps stopping on matte porcelain floor, subtle tactical jacket rustle`

#### `s09`｜长廊全景抓现行·背手藏卡嘴硬狡辩
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 5.0s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_corridor` ｜ `scene_angle: corridor_wide`（`C04` · `(4.24m, 3.04m, z=1.36m)` · `24mm` 微俯 `-5.7°` 朝南偏东 `80°`）｜ `shot_size: wide` ｜ `continuity_refs: ["s08"]`（`medium -> wide` 合规顺接）
- **出场角色**：`["rover", "aemeath"]`
- **180° 轴线、光线追踪透视顺序与防毁脸首帧锁（`blocking_axis`）**：`3.16m` 长廊北端朝南拍摄的全身双人对峙全景（`210cm` 主卧门顶 `y=8.3%` 与 `#98A1AA` 地砖 `y=89.5%` 全入安全框；次卧门在镜头后盲区，零多余门洞、零鞋柜）。**横向透视顺序 100% 锁定**：  
  1. **`FAR SCREEN-LEFT`（`x=7.1%`）**：近处走廊东墙北段两幅细黑框黑白几何小画；  
  2. **`SCREEN-LEFT-CENTER`（`x=26.9%`）**：远处 `1.80m` 无框敞开阳光餐厅门洞（透出深炭木餐桌与深炭灰咖啡杯）；  
  3. **中左（`x=51.0%`）**：`178cm` 漂泊者站在餐厅门洞外走廊中景，呈 `3/4` 正面朝右望向爱弥斯——**靠近北侧镜头的右外侧为解剖学右小臂（卷袖裸肤、严格零白绷带 + 黑手套）**，靠走廊南内侧为**缠白色绷带的解剖学左小臂 + 黑手套**，正胸金铭牌吊坠清晰；  
  4. **中右（`x=63.5%`）**：`163cm` 爱弥斯（同地面发顶齐平漂泊者眼眉，真实 `15cm` 半头差）站在主卧门前——**反瞬移防毁脸首帧设计**：首帧即处于**听声已受惊半回头朝左（`3/4` 正面朝向北侧镜头偏左）的抓现行态**（近镜头侧左太阳穴青白羽毛发夹与高马尾左侧羽翼饰清晰），右手还举着银色万能门卡停在胸腰间被抓个正着！镜中她闪电般将双手连卡背到身后藏好；  
  5. **`SCREEN-RIGHT`（`x=69.4%`）**：紧闭的浅冷鸽灰主卧门**右沿（西沿）**紧凑型黑晶刷卡锁（已退回暗态待机，`y=47.0%`）与 `100cm` 哑光银执手（`y=52.5%`）。
- **道具与姿态连贯锁（`prop_state`）**：黑晶锁因卡片移开退回暗态待机；首帧爱弥斯半回头举银卡被抓现行 → 镜中慌忙将银卡背手藏至身后挺直腰板狡辩；全廊灯具关闭。
- **文学画面与动作表演**：长廊全景里，人赃并获的爱弥斯浑身一激灵，闪电般“嗖”地把双手连同银色万能门卡藏到身后，后背贴着浅冷鸽灰主卧门挺直小腰板，耳根涨红却强装镇定地结巴编出一套“检测门锁固件”的轻科幻借口；左侧高她半头的漂泊者抱臂微挑眉梢，静静看她一本正经胡说八道。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Full-height wide two-shot (`corridor_wide`, `24mm` lens, `-5.7 deg` tilt, `#8E99A4` light cool mist-grey `3.16m` corridor, `#98A1AA` porcelain floor tiles visible to `y=89.5%`, ALL ceiling lights 100% OFF, ZERO extra doorways, ZERO shoe cabinet): exact horizontal order from left to right — two small monochrome geometric prints on the near east corridor wall on `FAR SCREEN-LEFT` (`x=7.1%`), sunlit `1.80m` open dining-room portal revealing the dark charcoal-wood table in `SCREEN-LEFT-CENTER` (`x=26.9%`), `178cm` Male Rover standing at `x=51.0%` facing right (outer anatomical RIGHT forearm closest to the north camera has bare rolled-sleeve skin with ZERO white bandage; inner anatomical LEFT forearm has white cloth bandage + black glove; gold chest dog-tag), `163cm` Aemeath at `x=63.5%` (`15cm` shorter, crown at Rover's eyebrow, cyan-white feathered clip on near-camera left temple) ALREADY startled half-turned toward `SCREEN-LEFT` caught red-handed holding the silver keycard at chest-waist height, and on `SCREEN-RIGHT` (`x=69.4%`) the closed `210cm` matte cool dove-grey (`#9EA7B0`) master bedroom door with dim standby black-glass card lock (`114cm`) and `100cm` matte-silver handle mounted strictly on the RIGHT (west) edge of the door leaf.
  - *Video Motion*：Caught red-handed in front of the dove-grey bedroom door, Aemeath jolts comically, whips both white-gloved hands behind her back to hide the silver keycard, stiffens upright on tiptoe, and stammers a flustered sci-fi excuse toward Male Rover while Rover watches calmly from `SCREEN-LEFT` with quiet amusement.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「没、没什么！我在检测门锁固件！」`（纯汉字 12 字｜含标点 15 字｜余量 +2.33s）
  - `emotion`: `startled stammer immediately shifting into flustered, faux-serious sci-fi bluffing excuse`
  - `sfx_prompt`: `quick panicked swish of gloved hands hiding card behind back, flustered tiny shoe shuffle on matte porcelain tile`

---

#### 【Act 2 后半（`s10 ~ s13` · 19.2s）场头硬锁 · 正式场景 `apt_dining`（南向开放式客餐大横厅·餐厅区）】
> - **开放式大横厅拓扑与东南晨光物理铁律**：日 · 清晨 `07:30–08:30` 内景。位于 `7.24m × 4.60m`（`33.30㎡`）无中置实心隔断墙的开放式客餐大横厅西区（餐厅净宽 `3.80m × 4.60m = 17.48㎡`，平顶净高 `280cm`）。当摄影机面朝正南（`+90°`）拍摄时：**画面远左侧（`FAR SCREEN-LEFT`）无隔墙通透衔接现代客厅低背模块沙发边缘**；**左后方（`BACK-LEFT`）两扇南向全景落地窗之间的 `960mm` 浅冷雾灰承重翼墙柱北向面**挂两幅细黑框黑白几何画（处于柔和自然漫射光中，**严禁画反物理左墙日晒硬光斑！**），柱前立 1 盏 **100% 断电关闭的三脚架冷灰布罩落地灯**；**后方居中（`BACK-CENTER`）为 `2.88m` 宽南向全景落地窗配 `#8A96A3` 冷雾灰薄纱帘**，窗外为《鸣潮》拉海洛/星炬学院清爽未来学园都市晨雾天际线；**画面右侧（`SCREEN-RIGHT`）为无窗浅冷雾灰西向分户实墙**（右后方西墙北段设 `1.80m` 敞开门洞连通内部卧室走廊，北侧无隔墙连通入户玄关）；**`5800K` 东南晨光由左后方落地窗斜射向右前方桌面、`#98A1AA` 岩板地面与右侧西实墙（`#A2ACB6` 受光面），顶部餐厅吊灯与全屋灯具 100% 断电关闭**。  
> - **餐桌双椅与高区分早餐双杯守恒锁**：`1520×850×750mm` 哑光深炭木斜腿餐桌（`#2B2624`）**全屋严格仅配左右 2 把木椅**（左椅后退净距 `700mm`、右椅后退净距 `680mm`，严禁第 3 把幽灵椅与前景吧台！）；`s10 ~ s14` 桌面严格锁定 **3 件套【左：爱弥斯专属纯白陶瓷带柄小牛奶杯 `#F4F6F8`（高 `8.8cm`）+ 中左：藤编面包篮（内置两只牛角包，宽 `23cm`）+ 右：漂泊者专属深炭灰哑光陶瓷咖啡杯 `#3A3F45`（高 `10.0cm`）】**，**严格零花瓶、零绿植、零端杯喝水动作**！

#### `s10`｜静搭杯旁审视·心虚破功憋笑
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 4.7s` ｜ `transition_in: dissolve (0.45s)`（跨空间短叠化：`apt_corridor → apt_dining`）｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: master_wide`（`C07` · `(6.88m, 4.24m, z=1.42m)` · `24mm` 微俯 `-6.0°` 全宅母本锚点）｜ `shot_size: wide` ｜ `continuity_refs: []`（挂载 `apt_dining_master_wide` 空景母板）
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与零双杯幻觉锁（`blocking_axis`）**：大横厅餐厅全景主机位（本镜至全片结束严守南侧 180° 轴线：**爱弥斯在左 `SCREEN-LEFT`，漂泊者在右 `SCREEN-RIGHT`**，`#98A1AA` 岩板地砖干净露至 `y=89.8%` 零前景吧台）。  
  - 左侧餐椅：爱弥斯（`aemeath`，`163cm`）端坐面向右方（开放式 `3/4` 朝右，左太阳穴青白羽毛发夹与左胸杯金星徽清晰），双手把银色门卡藏在桌沿下，面前桌左摆着专属纯白带柄小牛奶杯；  
  - 右侧餐椅：漂泊者（`rover`，`178cm`）从容端坐面向左方（`3/4` 朝左：近北侧机位前侧为**缠白色绷带的解剖学左小臂+黑手套，手腕自然静搭在桌面右侧深炭灰哑光陶瓷咖啡杯旁、指尖轻搭桌沿，严禁端杯或放杯动作防 I2V 双杯幻觉！** 靠窗内侧为裸肤无白绷带的右小臂+黑手套，正胸垂挂金色长方形铭牌吊坠）。
- **道具与姿态连贯锁（`prop_state`）**：桌面严格锁定 **3 件套【左：纯白陶瓷带柄小牛奶杯 + 中左：藤编牛角包面包篮 + 右：深炭灰哑光陶瓷咖啡杯】**，零花瓶零绿植，双杯全程静置桌面不被拿起；银色门卡暂藏于爱弥斯桌下双手中。
- **文学画面与动作表演**：叠化转入晨光斜洒的开放式阳光餐厅。两人已在深炭木餐桌两端落座：右侧漂泊者缠着白绷带的左手静搭在深炭灰咖啡杯旁，一句话不说，只用那双看透一切的金琥珀眼眸不动声色地盯着对面；左侧爱弥斯刚才“检测固件”的底气在无声注视下撑不过两秒，眼神心虚飘忽了一下，干脆破罐破摔，嘴角憋不住翘起一丝得意的小坏笑！
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Wide establishing shot of sunlit `#8E99A4` light cool mist-grey open-plan apartment dining hall (`master_wide`, `24mm` lens, `-6.0 deg` tilt, `#98A1AA` porcelain floor tiles cleanly visible to `y=89.8%` with zero foreground counter, open-plan sofa edge on far `SCREEN-LEFT` with ZERO dividing wall, two monochrome prints and UNLIT tripod floor lamp `OFF` at back-left pier, tall south panoramic sheer-curtained windows overlooking a misty futuristic academy-city skyline, `5800K` south-east morning sunlight slanting from back-left onto tabletop, floor, and windowless mist-grey right wall, ALL indoor lights 100% OFF): matte dark charcoal-wood dining table with STRICTLY ONLY TWO wooden chairs; `163cm` Aemeath seated on left chair facing right with hands hidden under table edge; `178cm` Male Rover seated on right chair facing left (near-camera white-bandaged LEFT forearm + black glove resting still beside mug, bare unbandaged RIGHT forearm, gold chest dog-tag); tabletop holds ONLY one pure white ceramic handled small milk mug (`x=36.8%`), one woven croissant bread basket (`x=46.3%`), and one deep charcoal-grey matte ceramic coffee mug (`x=64.6%`), strictly zero vase or plants.
  - *Video Motion*：With both mugs remaining completely untouched on the tabletop, Male Rover rests his white-bandaged left hand calmly beside the dark charcoal-grey coffee mug and gazes steadily across at Aemeath in amused silence; under his gaze, Aemeath squirms slightly with darting guilty eyes for a second before giving up her act and cracking into an irrepressible, smug mischievous grin, zero dialogue.
- **台词与原生音效**：
  - *（无台词 · `0` 发声）*
  - `sfx_prompt`: `subtle shift on wooden dining chair, tiny held breath breaking into a quiet suppressed snicker in crisp morning room tone`

#### `s11`｜破罐破摔得意·提前宣判破防【经典金句 #1】
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 4.8s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: angle_left_seat`（`C08` · `(7.54m, 4.86m, z=1.18m)` 坐姿视高 · `35mm` 微俯 `-5.5°` 朝南 `95.5°`）｜ `shot_size: medium` ｜ `continuity_refs: ["s10"]`
- **出场角色**：`["aemeath"]`
- **180° 轴线与五项构图同框锁（`blocking_axis`）**：左侧餐椅坐姿视高（`1.18m`）中近景。爱弥斯（`aemeath`，`163cm`）坐于左椅（`x=21.5%`，马尾顶 `y=21.0%`）呈开放式 `3/4` 正面朝右望向漂泊者：人物**左太阳穴青白羽毛小发夹**、高马尾**左侧发光青白羽翼饰与淡青丝带**、胸口正中**发光青蓝心形声痕**、马甲**左胸杯金色四角星徽**完整锁定无镜像；左后方为柔和漫射受光的 `#8E99A4` 承重翼墙柱（无反物理直射硬光斑）与**断电熄灭的三脚架灰布罩落地灯**（`x=17.6%, y=16.2%`）；中右后方铺满高大南向全景落地窗与冷雾灰薄纱帘晨光（`x=28%~100%`）；右下前景深炭木桌面清晰露出**纯白陶瓷带柄小牛奶杯**（`x=49.1%, y=64.9%`）与**藤编牛角包面包篮**（`x=66.9%, y=63.7%`）。
- **道具与姿态连贯锁（`prop_state`）**：爱弥斯双手仍藏在桌沿下尚未亮卡；右下桌面可见纯白小牛奶杯与藤编面包篮（两杯一篮零触碰，零花瓶零绿植）。
- **文学画面与动作表演**：既然装不下去，爱弥斯索性肩膀一耸、下巴骄傲微扬，金琥珀四角星芒大眼弯起小狐狸般狡黠又得意的光弧，冲对面的漂泊者哼哼一笑，提前宣判他的房门锁今晚彻底失效！
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Seated eye-level (`1.18m`) medium close-up (`angle_left_seat`, `35mm` lens, `-5.5 deg` tilt, ALL indoor lamps OFF): `163cm` Aemeath seated on the left wooden chair on `SCREEN-LEFT` (`x=21.5%`, ponytail crown at `y=21.0%`) in `3/4` front-right view looking right (cyan-white feathered clip strictly on left temple, glowing wing ornament on left side of ponytail, cyan heart mark centered on chest, gold star emblem on left bodice cup), hands still tucked below table edge, chin tilted up with a smug fox-like grin; softly lit `#8E99A4` pier (diffuse light, NO direct sun patch) and UNLIT grey tripod floor lamp (`OFF`) in `BACK-LEFT`, glowing south panoramic sheer-curtained windows across `CENTER-RIGHT`, and lower-right dark wood tabletop holding her pure white ceramic milk mug (`x=49.1%`) and woven croissant bread basket (`x=66.9%`), zero vase/plants.
  - *Video Motion*：Aemeath leans slightly forward in her chair, unable to contain a smug, bubbly giggle as she tilts her chin proudly toward `SCREEN-RIGHT` and delivers her teasing declaration while tabletop props stay untouched.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「哼哼，今晚你锁门也没用啦」` *(原味保留经典金句 #1)*（纯汉字 11 字｜含标点 12 字｜余量 +2.36s）
  - `emotion`: `smug, playful bubbly girl giggle, proud teasing lilt unable to hide her secret`
  - `sfx_prompt`: `light fabric rustle as she leans slightly forward on wooden dining chair`

#### `s12`｜一眼看穿外援·从容顺水推舟【经典金句 #2｜`C09` 全片唯一专属镜】
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 4.6s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: angle_right_side`（`C09` · `(7.20m, 6.02m, z=1.19m)` **坐姿视高** · `38mm` 微俯 `-5.5°` 朝西南 `151°`，**全片仅用于 `s12` 此 1 镜！**）｜ `shot_size: medium` ｜ `continuity_refs: ["s10"]`
- **出场角色**：`["rover"]`
- **180° 轴线与坐姿视高严锁（`blocking_axis`）**：右侧餐椅反打坐姿视高（`z=1.19m` 精准匹配坐姿发顶 `136cm` 于 `y=10.5%`）中近景。`5800K` 南窗晨光从 `SCREEN-LEFT` 左缘斜切入画，背景为柔和受光的**无窗浅冷雾灰西向分户实墙（`#8E99A4` / 受光 `#A2ACB6`，走廊门洞严格在右画框外，右侧零窗户）**及上方散景中 **100% 断电不亮的深色极简吊灯轮廓**。左下前景深炭木桌角稳稳摆着**漂泊者专属深炭灰哑光陶瓷咖啡杯（`#3A3F45`, `x=29.9%, y=87.4%`）**；漂泊者（`rover`，`178cm`）坐于右椅呈 `3/4` 正面朝左望向爱弥斯：近镜头侧**缠白色绷带的解剖学左小臂+黑机能手套**自然搭在深炭灰咖啡杯旁的桌沿上（不端杯），靠窗内侧为**卷袖裸露无白绷带的右小臂+黑手套**，正胸垂挂金色长方形铭牌吊坠，双耳小黑耳钉。
- **道具与姿态连贯锁（`prop_state`）**：左下前景桌面静置深炭灰哑光陶瓷咖啡杯（不被拿起）；背景吊灯 100% 断电熄灭；零花瓶零绿植。
- **文学画面与动作表演**：漂泊者早听见清晨玄关外开门响，不用猜也知道是谁送来的“作案工具”。他缠着白绷带的左小臂随意搭在深炭灰咖啡杯旁，眉峰微扬，眼底漾开一丝看破不说破的温和笑意，顺着她的话慢悠悠发问。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Seated eye-level (`1.19m` height, `38mm` lens, `-5.5 deg` tilt) reverse medium close-up (`angle_right_side`, crisp `5800K` morning daylight entering from `SCREEN-LEFT`, solid windowless `#8E99A4/#A2ACB6` light cool mist-grey West wall and softly blurred UNLIT dark pendant fixture `OFF` behind, strictly NO windows and NO doorway on right): lower-left dark charcoal-wood tabletop corner holds the deep charcoal-grey matte ceramic coffee mug (`#3A3F45`, `x=29.9%, y=87.4%`); seated on the right chair (`crown y=10.5%`) in `3/4` front-left view looking left is `178cm` Male Rover (near-camera white-bandaged LEFT forearm + black tactical glove resting beside the dark grey mug; inner bare-skin RIGHT forearm with ZERO white bandage; gold rectangular dog-tag centered on chest, black stud earrings), calm golden-amber eyes showing warm knowing amusement.
  - *Video Motion*：Without picking up the coffee mug, Male Rover raises one eyebrow slightly with a calm, knowing half-smile, lightly tapping one black-gloved left fingertip on the dark wood tabletop beside the mug as he asks his unhurried question toward `SCREEN-LEFT`.
- **台词与原生音效**：
  - `speaker`: `rover`
  - `text`: `「哦？琳奈给你准备了什么」` *(原味保留经典金句 #2)*（纯汉字 10 字｜含标点 11 字｜余量 +2.38s）
  - `emotion`: `calm, warm knowing amusement, unhurried low-mid baritone with gentle dry humor`
  - `sfx_prompt`: `subtle tap of gloved fingertip resting lightly on matte dark wood tabletop`

#### `s13`｜亮出王牌底牌·高举万能门卡【经典金句 #3】
- **幕次 / 时长 / 转场**：Act 2 ｜ `target_duration: 5.1s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: angle_left_seat`（`C08` 推近左椅近景特写）｜ `shot_size: close_up` ｜ `continuity_refs: ["s11"]`
- **出场角色**：`["aemeath"]`
- **180° 轴线与站位锁（`blocking_axis`）**：左侧餐椅爱弥斯坐姿近景特写（胸口及桌面以上含举卡双手，朝向画面偏右）。爱弥斯（`aemeath`，左太阳穴青白羽毛小发夹、高马尾左侧发光青白羽翼饰、胸口青蓝心形声痕、左胸杯金四角星徽严正无镜像）双手白手套从桌下“唰”地举起那张标准信用卡尺寸（`8.56×5.4cm`）拉丝银色发光特制万能门卡，亮在胸前锁骨偏右侧（绝不遮挡嘴部与五官），背景为柔和虚化的南向全景落地窗冷雾灰纱帘晨光。
- **道具与姿态连贯锁（`prop_state`）**：`8.56×5.4cm` 拉丝银色特制万能门卡被爱弥斯双手高举在胸前偏右侧高光展示。
- **文学画面与动作表演**：见连外援名字都被一语道破，爱弥斯索性大大方方摊牌，双手白手套“唰”地把银色发光特制万能门卡从桌下举到胸前亮给漂泊者看，金琥珀星芒大眼闪闪发亮，像握着尚方宝剑一样神气活现地宣布！
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Seated close-up on Aemeath (`angle_left_seat`, crisp `5800K` morning window daylight through cool mist-grey sheer curtains behind, ALL lamps OFF): `163cm` Aemeath in `3/4` front-right view (cyan-white feathered hair clip strictly on left temple, glowing wing ornament on left side of ponytail, cyan heart mark centered on chest, gold star emblem on left bodice cup) proudly holding up the credit-card-sized (`8.56x5.4cm`) brushed silver master keycard with subtle cyan edge glow in both white-gloved hands beside her collarbone without blocking her face, beaming with triumphant mischief.
  - *Video Motion*：Aemeath whips both white-gloved hands up from below the table to present the gleaming `8.56x5.4cm` silver master keycard at chest height, giving it a proud little shake as she declares her trump card brightly toward `SCREEN-RIGHT`.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「特制万能门卡，专门治你锁门！」` *(原味保留经典金句 #3)*（纯汉字 12 字｜含标点 14 字｜余量 +2.43s）
  - `emotion`: `triumphant, bright spirited girl declaration with playful bragging emphasis`
  - `sfx_prompt`: `crisp whoosh of white-gloved hands raising sleek keycard into morning light`

---

### 第三幕（Act 3）：温柔缴械与贴耳反杀（`s14 ~ s19`｜共 29.0s）

> **【第三幕场头延续锁 · 正式场景 `apt_dining`（南向开放式客餐大横厅·餐厅区）】**  
> - 全屋同套 `#8E99A4` 浅冷雾灰微肌理墙面 + `#98A1AA` 冷雾灰岩板砖 + `60mm` `#22262A` 深炭黑踢脚线 + `5800K` 东南斜射纯自然晨光（吊灯、左后翼墙柱前灰罩落地灯、吸顶筒灯 100% 断电关闭，东侧无中置隔断墙）。  
> - **靠窗南侧绕行动线与桌面 4 件套演进硬锁**：  
>   1. **`s14` 绕行铁律**：漂泊者必须沿深炭木餐桌**靠窗南侧（桌后侧，`Y≈7.42m`）**从右椅绕行至左椅爱弥斯右侧桌畔 `(7.48m, 7.22m)` 面朝西北偏左——如此既零穿桌，又使**近桌面/近镜头侧恒为缠白绷带的解剖学左手（负责抽卡放桌、撑桌沿），靠窗/靠椅背侧恒为裸肤无白绷带的解剖学右手（负责轻揉发顶、扶椅背），双臂各居一侧 100% 零胸前交叉**！  
>   2. **道具守恒演进**：`s14` 桌面保持 **3 件套【左纯白小牛奶杯 + 中左藤编牛角包篮 + 右深炭灰咖啡杯】**；**`s15` 漂泊者将银色门卡平放于藤编面包篮右侧（`x=51.9%, y=67.6% <= 88%`）后，`s16 ~ s25` 全程恒定锁定 4 件套【左纯白小牛奶杯 + 中左藤编牛角包篮 + 中右平躺银色门卡 + 右深炭灰咖啡杯】，严格零花瓶、零绿植**！

#### `s14`｜起身南侧绕桌·停步椅畔对视【尾帧链 #1 源头母镜】
- **幕次 / 时长 / 转场**：Act 3 ｜ `target_duration: 4.6s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`（供 `s15` 提取切点尾帧，**Phase 5 必先拍先审喊卡！**）
- **空间与机位**：`apt_dining` ｜ `scene_angle: master_wide`（`C07` · `24mm` 微俯 `-6.0°`）｜ `shot_size: wide` ｜ `continuity_refs: ["s10"]`（**相机包含树铁律：广角母镜仅引 `s10` 广角，严禁引 `s13` 特写，杜绝生成第 3 把幽灵椅！**）
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与南侧绕行反瞬移锁（`blocking_axis`）**：大横厅餐厅全景主机位（严格仅左、右 2 把餐椅）。漂泊者（`rover`，`178cm`）向西推开右餐椅（利用 `680mm` 充裕退距）从容起身，**沿深炭木餐桌靠落地窗的南侧（桌后侧，`Y≈7.42m`）向左（向东）稳步走过**，停在左椅爱弥斯右侧桌后角 `(7.48m, 7.22m)`（`x=36.3%, crown y=22.9%`），呈 `3/4` 正面朝左微垂眸俯视坐姿爱弥斯——此时**靠近深炭木桌面一侧（前侧）精准为他缠白色绷带的解剖学左小臂+黑手套，靠近南窗与爱弥斯椅背一侧精准为他卷袖裸肤无白绷带的解剖学右小臂+黑手套**；左椅上的爱弥斯（`aemeath`，`163cm`，坐姿马尾顶 `y=42.8%`）双手仍举着银色门卡仰起小脸追随他。**反瞬移硬红线：本镜切点结束帧漂泊者刚刚站定，双臂自然垂在身侧，严禁在本镜提前伸手触碰门卡或摸头！**
- **道具与姿态连贯锁（`prop_state`）**：右椅空出留在桌右（全屋共 2 把椅）；爱弥斯坐左椅双手仍举着银色门卡；桌面保持 **3 件套【左纯白小牛奶杯 + 中左藤编牛角包篮 + 右深炭灰咖啡杯】**，面包篮右侧留出干净空位。
- **文学画面与动作表演**：面对神气活现亮出王牌的爱弥斯，漂泊者一言不发地推开右侧餐椅站起身，修长挺拔的身影沿着餐桌靠落地窗的南侧晨光不疾不徐绕过来，稳稳停在她身旁半步处垂眸看着她。爱弥斯举着门卡一路仰起小脑袋，嚣张气焰顿时矮了半截。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Wide shot of sunlit `#8E99A4` light cool mist-grey open-plan dining hall (`master_wide`, `24mm` lens, `-6.0 deg` tilt, `#98A1AA` porcelain floor tiles, ALL indoor lamps OFF, STRICTLY ONLY TWO wooden chairs, zero vase/plants): `163cm` Aemeath remains seated on the left chair holding up the silver keycard in both white-gloved hands; `178cm` Male Rover pushes the right chair back and rises to walk around the south window-side (behind the dark charcoal-wood table) toward her (table-side anatomical LEFT forearm wrapped in white bandage + black glove, window/chair-back-side anatomical RIGHT forearm bare skin with ZERO white bandage, gold chest dog-tag); tabletop holds ONLY the white ceramic milk mug (left), woven croissant basket (center-left), and dark charcoal-grey coffee mug (right).
  - *Video Motion*：Male Rover smoothly stands up from the right chair, walks calmly leftward along the south window-side behind the dark charcoal-wood dining table, and stops cleanly right beside seated Aemeath (`x=36.3%`) looking down at her while Aemeath tilts her head up still holding the silver keycard; Rover's hands remain cleanly at his sides WITHOUT touching the card yet at the end frame, zero dialogue.
- **台词与原生音效**：
  - *（无台词 · `0` 发声）*
  - `sfx_prompt`: `soft slide of wooden dining chair on matte porcelain tile, calm measured footsteps behind table stopping beside left chair`

#### `s15`｜左手抽卡平放·右手轻揉发顶【尾帧链 #1 子镜｜经典金句 #4】
- **幕次 / 时长 / 转场**：Act 3 ｜ `target_duration: 5.4s` ｜ `transition_in: cut` ｜ **`chain_from_prev_last_frame: true`（无缝提取 `s14` 精确切点尾帧作为首帧！）**
- **空间与机位**：`apt_dining` ｜ `scene_angle: master_wide`（`C07` · `24mm`）｜ `shot_size: wide` ｜ `continuity_refs: ["s14"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与双臂零交叉动作锁（`blocking_axis`）**：无缝承接 `s14` 尾帧。站在左椅南侧桌畔朝左的漂泊者（`178cm`）双臂顺位分拍执行，**100% 零交叉穿模**：  
  - **第 1 拍（近桌面侧白绷带左手抽卡放桌）**：伸出靠近桌面一侧的**解剖学左手（小臂严格缠绕白色绷带 + 黑色机能手套）**，轻巧干脆地从爱弥斯白手套双手中抽走 `8.56×5.4cm` 拉丝银色万能门卡，顺手将其**平放在深炭木桌面藤编面包篮右侧的中右空位上（精准落于 `x=51.9%, y=67.6% <= 88%` 安全框黄金区，介于面包篮与右端深炭灰咖啡杯之间）**；  
  - **第 2 拍（靠椅背侧裸肤右手轻揉发顶）**：紧接着抬起靠近椅背/南窗一侧的**解剖学右手（小臂卷袖裸露健康皮肤、严格无白色绷带 + 黑色机能手套）**，掌心温柔落在坐姿爱弥斯的玫瑰粉发顶轻轻揉了一下（避开左太阳穴青白羽毛小发夹）。
- **道具与姿态连贯锁（`prop_state`）**：银色万能门卡自爱弥斯手中被抽走，**正式平躺落定于桌面面包篮右侧（桌面升级为 4 件套：【左纯白小牛奶杯 + 中左藤编面包篮 + 中右平躺银色门卡 + 右深炭灰咖啡杯】）**；爱弥斯双手抓空微缩脖子。
- **文学画面与动作表演**：没等爱弥斯反应过来，漂泊者已伸出缠着白绷带的左手，不费吹灰之力将她手里的银色万能门卡抽走，“啪嗒”一声平放在桌面藤编面包篮身旁，紧接着抬起右掌在她发顶宠溺又笃定地揉了揉，温声宣布没收作弊工具。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Chained directly from `s14` exact trimmed last frame (`chain_from_prev_last_frame: true`).
  - *Video Motion*：Continuing seamlessly from `s14` with ZERO arm crossing, standing `178cm` Male Rover reaches out with his table-side white-bandaged LEFT hand (black glove) to gently pluck the `8.56x5.4cm` silver keycard from seated Aemeath's hands and lays the silver card flat onto the dark charcoal-wood tabletop just to the right of the woven bread basket (`x=51.9%, y=67.6%`), then raises his window-side unbandaged bare-forearm RIGHT hand (black glove) to affectionately pat the top of Aemeath's rose-pink head as he speaks calmly; Aemeath blinks in stunned disbelief at her empty hands.
- **台词与原生音效**：
  - `speaker`: `rover`
  - `text`: `「没收了，第三天可不能作弊」` *(原味保留经典金句 #4)*（纯汉字 11 字｜含标点 12 字｜余量 +2.96s）
  - `emotion`: `gentle, teasing affectionate authority, warm steady baritone with a faint fond smile`
  - `sfx_prompt`: `soft crisp tap of silver keycard laid flat onto matte dark wood tabletop, gentle brush of gloved palm patting silky hair`

#### `s16`｜鼓腮炸毛抗议·委屈喊失眠【经典金句 #5】
- **幕次 / 时长 / 转场**：Act 3 ｜ `target_duration: 4.8s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: angle_left_seat`（`C08` · `z=1.18m` · `35mm` 微俯 `-5.5°`）｜ `shot_size: medium` ｜ `continuity_refs: ["s11"]`
- **出场角色**：`["aemeath"]`
- **180° 轴线与右下银卡安全框锁（`blocking_axis`）**：左侧餐椅坐姿中近景（单人干净构图，视线大仰角朝向画面右上方站立的漂泊者）。爱弥斯（`aemeath`，`163cm`，坐于左椅 `x=21.5%`，左太阳穴青白羽毛小发夹、高马尾左侧发光青白羽翼饰、胸口青蓝心形声痕、左胸杯金四角星徽严正锁定）双手白手套攥成小拳头抵在桌沿，气鼓鼓地鼓起脸颊仰头望向右上方抗议；**画面右下前景深炭木桌面上清晰同框呈现：纯白陶瓷带柄小牛奶杯（`x=49.1%`）、藤编牛角包面包篮（`x=66.9%`）以及刚被没收平躺在面包篮右侧的银色万能门卡（`x=75.6%, y=69.3%`，稳居 `2.05:1` 安全框内！）**，左后熄灭三脚架落地灯与右后冷雾灰纱帘落地窗干净统一。
- **道具与姿态连贯锁（`prop_state`）**：桌面右下前景清晰可见纯白小牛奶杯 + 藤编面包篮 + **面包篮右侧平躺的 `8.56×5.4cm` 银色万能门卡**（零花瓶零绿植）；爱弥斯双手握拳抵桌抗议。
- **文学画面与动作表演**：眼睁睁看着秘密武器躺进桌面“没收区”，爱弥斯瞬间炸毛，双手白手套攥成小拳头按在纯白小牛奶杯旁的桌沿，腮帮子鼓得圆圆的，仰起小脸冲身旁高大的漂泊者又急又委屈地大声抗议。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Seated medium close-up on Aemeath (`angle_left_seat`, `35mm` lens, `-5.5 deg` tilt, crisp `5800K` morning window light, UNLIT grey tripod floor lamp `OFF` in back-left): `163cm` Aemeath seated on left chair (`x=21.5%`) looking steeply UP toward upper `SCREEN-RIGHT` (toward standing Rover off-camera), cheeks puffed in an indignant cute pout with white-gloved hands balled into tiny fists on table edge (cyan-white feathered clip on left temple, glowing wing ornament on left side of ponytail, cyan heart mark centered on chest, gold star emblem on left bodice cup); in lower-right foreground on the dark charcoal-wood tabletop sit her pure white ceramic milk mug (`x=49.1%`), the woven croissant bread basket (`x=66.9%`), and the confiscated silver keycard lying flat right beside the basket (`x=75.6%, y=69.3%`), strictly zero vase/plants.
  - *Video Motion*：Aemeath puffs her cheeks with a flustered blush, presses her tiny white-gloved fists lightly on the table edge, and looks up-right to protest with animated, needy exasperation while the white milk mug, bread basket, and flat silver keycard stay untouched on the tabletop.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「喂！那我今晚又要失眠了！」` *(原味保留经典金句 #5)*（纯汉字 10 字｜含标点 12 字｜余量 +2.58s）
  - `emotion`: `pouty, flustered playful protest, bright animated girl voice tinged with cute needy complaint`
  - `sfx_prompt`: `tiny indignant huff, light rustle of ruffled sleeve cuffs on table edge`

#### `s17`｜左手撑桌俯身·拉平视线高度
- **幕次 / 时长 / 转场**：Act 3 ｜ `target_duration: 4.4s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: master_wide`（`C07` 推近餐桌左侧双人中景）｜ `shot_size: medium` ｜ `continuity_refs: ["s15"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与反瞬移俯身过渡锁（`blocking_axis`）**：餐桌东端左椅双人中景（专为 `s18` 齐平贴耳特写建立真实物理俯身轨迹，杜绝站立到贴耳的瞬移！）。左侧爱弥斯坐左椅（`SCREEN-LEFT`）；站在她右侧餐桌南侧角的漂泊者（`rover`，`178cm`，`SCREEN-RIGHT`）将近桌面侧**缠白色绷带的解剖学左手（黑手套）**轻撑在深炭木桌沿（纯白牛奶杯、面包篮与平躺银卡后侧），靠窗侧**卷袖裸露无白绷带的解剖学右手（黑手套）**轻搭在左椅 `81cm` 低靠背上缘，修长上身从容俯低弯下腰，将自己的面庞高度一路拉平至与坐姿爱弥斯齐平并拉近至 `12cm` 内；爱弥斯怔怔收住鼓腮，微屏呼吸往椅背缩了半寸。
- **道具与姿态连贯锁（`prop_state`）**：前景桌沿可见纯白小牛奶杯、藤编面包篮与平躺银色门卡；漂泊者完成由站立到俯身齐平的物理过渡。
- **文学画面与动作表演**：听着她理直气壮喊“又要失眠”，漂泊者非但没退开，反而将缠着白绷带的左手轻轻撑在深炭木桌沿、右手扶住她椅背，高大的身影在清透东南晨光中缓缓俯下腰来，一点点将视线拉平到与她呼吸相闻的距离。爱弥斯瞬间忘了抗议，心跳漏了一拍。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Medium two-shot framed from `master_wide` on the left end of the dark charcoal-wood dining table (`apt_dining`, `5800K` south-east morning window light behind, UNLIT tripod floor lamp back-left, ALL lamps OFF): `163cm` Aemeath seated on left chair (`SCREEN-LEFT`); beside her on `SCREEN-RIGHT`, `178cm` Male Rover places his table-side white-bandaged LEFT hand (black glove) on the tabletop edge behind the white milk mug, bread basket, and flat silver keycard, rests his window-side bare-forearm unbandaged RIGHT hand on the top of her `81cm` chair back, and begins leaning his upper body smoothly downward toward her eye level.
  - *Video Motion*：Supporting himself lightly with his white-bandaged left hand on the dark wood table edge and unbandaged right hand on her chair back, Male Rover leans slowly and steadily down until his face reaches exact eye level close beside seated Aemeath; Aemeath freezes mid-pout, blinking wide-eyed as he draws close, zero dialogue.
- **台词与原生音效**：
  - *（无台词 · `0` 发声）*
  - `sfx_prompt`: `soft creak of wooden chair back, quiet steady breath as he leans down close`

#### `s18`｜齐平贴耳低语·温柔绝杀反问【经典金句 #6】
- **幕次 / 时长 / 转场**：Act 3 ｜ `target_duration: 4.7s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: angle_left_seat`（`C08` 双人齐平视高近景特写）｜ `shot_size: close_up` ｜ `continuity_refs: ["s17"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与双人齐平构图锁（`blocking_axis`）**：双人齐平视高近景特写（承接 `s17` 俯身到位高度 `z≈1.34m`，后方南向全景落地窗 `#8A96A3` 冷雾灰纱帘晨光柔和虚化）。画面左侧（`SCREEN-LEFT`, `x=21.5%`）爱弥斯（`aemeath`，`3/4` 朝右，左太阳穴青白羽毛小发夹清晰，金琥珀四角星芒瞳孔蓦地放大、双颊泛起明显粉红晕染）；画面中偏右（`SCREEN-RIGHT`, `x=43.5%, crown y=19.1%`）已俯身齐平的漂泊者（`rover`，`3/4` 侧面朝左凑近爱弥斯左耳侧前方约 `12cm`，微乱黑短发与后颈细低马尾、双耳小黑耳钉、领口金边与胸前金色铭牌吊坠上缘清晰），薄唇微启，用低沉带笑的气声轻轻反问。
- **道具与姿态连贯锁（`prop_state`）**：两人面部齐平相距约 `12cm`；桌面 4 件套静置于画外下方不变。
- **文学画面与动作表演**：清冽晨光勾勒出两人近在咫尺的轮廓。漂泊者停在她耳畔侧前方，金琥珀色的眼眸里盛满不动声色的偏爱与戏谑，压低温润磁性的嗓音轻轻抛出一句反问——短短八个字，直接把爱弥斯所有小心思击得溃不成军。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Intimate eye-level close-up two-shot (`angle_left_seat`, soft bokeh of cool mist-grey sheer curtains and `5800K` morning sunbeams behind, ALL lamps OFF): on `SCREEN-LEFT`, Aemeath (cyan-white feathered clip strictly on her left temple, glowing cyan heart mark at upper chest) sits frozen with wide starry golden-amber eyes and a rising rosy blush; on `SCREEN-RIGHT` (`x=43.5%`, crown safely at `y=19.1%`) at the exact same horizontal eye level, Male Rover (black stud earring, messy black hair with thin nape rat-tail, gold collar trim and top of gold chest dog-tag) leans within `12cm` of her left ear with a warm, low teasing half-smile.
  - *Video Motion*：Holding steady at her eye level close beside her ear, Male Rover speaks softly in a low, warm magnetic tone with a subtle fond curve at the corner of his lips; Aemeath's starry pupils dilate and a vivid blush blooms across her cheeks and ears.
- **台词与原生音效**：
  - `speaker`: `rover`
  - `text`: `「谁说今晚要锁门了？」` *(原味保留经典金句 #6)*（纯汉字 8 字｜含标点 9 字｜余量 +2.92s）
  - `emotion`: `low, intimate warm teasing whisper close to ear, calm magnetic baritone with gentle fondness`
  - `sfx_prompt`: `very quiet close-up breath, faint rustle of hair ribbon in still morning air`

#### `s19`｜脸红星瞳暴击·惊喜确认防反悔【经典金句 #7】
- **幕次 / 时长 / 转场**：Act 3 ｜ `target_duration: 5.1s` ｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: angle_left_seat`（`C08` 左椅单人近景特写）｜ `shot_size: close_up` ｜ `continuity_refs: ["s18"]`
- **出场角色**：`["aemeath"]`
- **180° 轴线与站位锁（`blocking_axis`）**：爱弥斯单人近景特写（`3/4` 朝右微仰头追随正在从容直起身的漂泊者视线）。爱弥斯（`aemeath`，人物左太阳穴青白羽毛小发夹、高马尾左侧发光青白羽翼饰、胸口正中青蓝心形声痕、左胸杯金四角星徽 100% 锁定）满脸通红到耳尖，双手白手套激动地合拢交握在胸前，金琥珀四角星芒大眼亮得惊人。
- **道具与姿态连贯锁（`prop_state`）**：爱弥斯仍坐于左椅，双手白手套交握胸前；桌面 4 件套静置于画外下方不变。
- **文学画面与动作表演**：爱弥斯整个人像被按了暂停键般红着脸呆滞了半秒，随即巨大的惊喜从眼底轰然炸开——她结结巴巴确认了头两个字，紧接着双手交握抵在胸前，仰起亮晶晶的星芒大眼追着他急切叮嘱，生怕他下一秒反悔。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Close-up on Aemeath (`angle_left_seat`, crisp `5800K` natural morning daylight through cool mist-grey sheer curtains behind): `163cm` Aemeath in `3/4` front-right view looking slightly up-right with a bright rosy blush across her cheeks, both white-gloved hands clasped excitedly in front of her glowing cyan chest heart mark (cyan-white feathered hair clip strictly on left temple, glowing wing ornament on left side of high ponytail, gold star emblem on left bodice cup), starry golden-amber eyes sparkling with pure joy.
  - *Video Motion*：Aemeath blinks twice in stunned rosy-cheeked shock, then lights up with overwhelming joy, clasping her white-gloved hands at her chest and leaning slightly up-right to exclaim eagerly so he cannot take his words back.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「真、真的吗？！你不许反悔哦！」` *(原味保留经典金句 #7)*（纯汉字 10 字｜含标点 14 字｜余量 +2.88s）
  - `emotion`: `flustered stammer instantly blooming into breathless sparkling joy, sweet urgent girl voice`
  - `sfx_prompt`: `sharp little gasp of surprise followed by cheerful rustle of white gloves clasping together`

---

### 第四幕（Act 4）：轻快起身挽臂反将（`s20 ~ s25`｜共 29.3s）

> **【第四幕场头延续锁 · 正式场景 `apt_dining`（南向开放式客餐大横厅·餐厅区）】**  
> - 全屋同套 `#8E99A4` 浅冷雾灰微肌理墙面 + `#98A1AA` 冷雾灰岩板砖 + `60mm` `#22262A` 深炭黑踢脚线 + `5800K` 东南纯自然晨光（吊灯、左后角三脚架灰罩落地灯、吸顶筒灯 100% 断电关闭）。  
> - **餐桌南侧窗前站位、尺度与节奏收紧铁律**：  
>   1. **方位纠偏锁死**：`s20 ~ s24` 采用 `C10 (window_standing_medium, 32mm, pitch -5.5°)` 朝正南拍摄——两人同地面并肩站立于**餐桌南侧（桌后）的全景落地窗前** `(7.12m, 7.56m)` & `(6.68m, 7.56m)`！前景画底（`y=77.3%~88%`）掠过 `75cm` 深炭木餐桌南沿及**平躺在桌面上的银色万能门卡（`x=54.0%, y=83.6%` 稳居 `2.05:1` 安全框！）**；左后方为熄灭的三脚架灰罩落地灯（`x=14.4%, y=31.2%`），后景满幅南向全景落地窗冷雾灰纱帘与清爽未来学园都市晨雾天际线。  
>   2. **身高与解剖学挽臂锁**：`178cm` 漂泊者（`SCREEN-RIGHT`, `x=57.0%, crown y=14.3%`）高出 `163cm` 爱弥斯（`SCREEN-LEFT`, `x=43.0%, crown y=22.9%`）精准 **`15cm` 半头差**（爱弥斯发顶齐平漂泊者眼眉）；两人面朝北侧镜头微对视——**靠近左侧爱弥斯的内侧手臂为漂泊者的解剖学右臂（卷袖裸肤、严格零白绷带 + 黑手套），爱弥斯双手挽住的正是他的右臂**；**漂泊者位于画面右侧外沿前景的手臂为他的解剖学左臂（严格缠绕白色绷带 + 黑手套）**，全程清晰外露！  
>   3. **去慢动作广播体操感**：`s20`（`4.3s`）与 `s21`（`4.3s`）紧凑衔接、动作轻快灵动，融入真实欢快轻笑气声与衣料摩擦，彻底杜绝机械分解慢动作！

#### `s20`｜轻快撑桌起身·站至窗前并立【尾帧链 #2 源头母镜】
- **幕次 / 时长 / 转场**：Act 4 ｜ `target_duration: 4.3s`（收紧节奏！）｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`（供 `s21` 提取切点尾帧，**Phase 5 必先拍先审喊卡！**）
- **空间与机位**：`apt_dining` ｜ `scene_angle: window_standing_medium`（`C10` · `(6.90m, 4.72m, z=1.42m)` · `32mm` 微俯 `-5.5°` 朝正南 `90°`）｜ `shot_size: medium` ｜ `continuity_refs: ["s15"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与反瞬移站位锁（`blocking_axis`）**：餐桌南侧（桌后）落地窗前站立中景。画面下沿（`y=77.3%~88%`）可见 `75cm` 深炭木餐桌南沿及纯白小牛奶杯、藤编面包篮与**平躺在面包篮右侧的银色万能门卡（`x=54.0%, y=83.6%`）**；左后方三脚架灰罩落地灯断电关闭（`x=14.4%, y=31.2%`），后方为冷雾灰纱帘与星炬学院风格未来学园都市晨景。画面中偏右（`SCREEN-RIGHT`, `x=57.0%`）漂泊者（`rover`，`178cm`，发顶 `y=14.3%`）已直起身站在餐桌南侧窗前面向北侧镜头微偏左（内侧靠左为**卷袖裸肤无白绷带的右小臂+黑手套**，外侧靠右前景为**缠白色绷带的左小臂+黑手套**，正胸垂挂金色长方形铭牌吊坠）；画面中偏左（`SCREEN-LEFT`, `x=43.0%`）爱弥斯（`aemeath`，`163cm`）双手白手套轻撑桌沿向东推开左椅（`700mm` 充裕退距），欢快灵巧地一跃站起，一步迈到餐桌南侧漂泊者身旁左侧站定（发顶 `y=22.9%` 精准齐平漂泊者眼眉）。**反瞬移硬红线：切点结束帧爱弥斯刚刚轻盈站定、双手收至胸前带起雀跃轻笑气声，严禁在本镜提前挽臂！**
- **道具与姿态连贯锁（`prop_state`）**：左椅轻推退开半步（全屋严格仅 2 把餐椅）；桌面下沿 4 件套（含 `y=83.6%` 平躺银色门卡）静置不变；两人完成“一坐一站 → 窗前并立”流畅过渡。
- **文学画面与动作表演**：生怕漂泊者反悔溜走，爱弥斯嘴角带笑发出一声轻快气声，双手往深炭木桌沿利落一撑，推开左椅轻盈跳起身来，一步蹦到餐桌南侧落地窗前的漂泊者身旁站定——那张曾被视若珍宝的银色万能门卡早被她忘在了身前桌面上。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Standing medium two-shot (`window_standing_medium`, `32mm` lens, `-5.5 deg` tilt, `z=1.42m`, `#8E99A4` light cool mist-grey hall, UNLIT tripod grey-shade floor lamp `OFF` at `x=14.4%, y=31.2%`, tall south panoramic windows with `#8A96A3` cool mist-grey sheer curtains overlooking a misty futuristic academy-city skyline, lower-frame `75cm` dark charcoal-wood tabletop at `y=77.3%` showing the white milk mug, croissant basket, flat confiscated silver keycard at `x=54.0%, y=83.6%`, and dark grey coffee mug): standing behind the south side of the table on `SCREEN-RIGHT` (`x=57.0%`, crown `y=14.3%`) is `178cm` Male Rover facing front-left (inner anatomical RIGHT forearm toward left has bare skin with ZERO white bandage; outer anatomical LEFT forearm on right foreground is wrapped in white cloth bandage + black glove; gold chest dog-tag); on `SCREEN-LEFT`, `163cm` Aemeath presses her white-gloved palms briskly on the table edge pushing her left chair back as she springs up to join him behind the table.
  - *Video Motion*：In one brisk, lively motion without slow-motion lag, Aemeath pushes her wooden chair back, springs lightly to her feet with a soft happy breathy giggle, and steps right beside Male Rover on the window side of the table (`x=43.0%`, her crown `y=22.9%` at `178cm` Rover's eyebrow level), hands drawn cleanly in front of her chest WITHOUT linking his arm yet at the end frame, zero spoken words.
- **台词与原生音效**：
  - *（无台词 · `0` 发声）*
  - `sfx_prompt`: `brisk palm press on wooden tabletop, light chair slide on porcelain tile, lively rustle of skirt and soft happy breathy giggle`

#### `s21`｜一气呵成挽右臂·甜笑歪头贴肩【尾帧链 #2 子镜｜硬门留白 `0` 台词】
- **幕次 / 时长 / 转场**：Act 4 ｜ `target_duration: 4.3s`（收紧节奏！）｜ `transition_in: cut` ｜ **`chain_from_prev_last_frame: true`（无缝提取 `s20` 精确切点尾帧作为首帧！）**
- **空间与机位**：`apt_dining` ｜ `scene_angle: window_standing_medium`（`C10` · `32mm`）｜ `shot_size: medium` ｜ `continuity_refs: ["s20"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与解剖学挽臂严锁（`blocking_axis`）**：无缝承接 `s20` 尾帧，气韵连贯不停顿！站在餐桌南侧窗前左侧（`SCREEN-LEFT`）的爱弥斯（`163cm`，左太阳穴青白羽毛发夹与高马尾左侧青白羽翼饰朝向漂泊者侧清晰）顺势轻快横跨半步，双手白手套欢快挽紧漂泊者靠近她这一侧的**解剖学右臂（卷袖裸露小臂皮肤、严格无任何白色绷带 + 黑色机能手套）**，并把玫瑰粉长发小脑袋顺势歪靠在漂泊者宽稳的右肩上；站在右侧（`SCREEN-RIGHT`）的漂泊者（`178cm`）身形微顿后自然放松接住她，外侧（画面右侧前景）的**解剖学左小臂（严格缠绕白色绷带 + 黑色机能手套）**清晰垂落外露，正胸金色长方形铭牌吊坠与下方 `y=83.6%` 桌面平躺银卡稳定如一。
- **道具与姿态连贯锁（`prop_state`）**：爱弥斯双手紧挽漂泊者无白绷带的右臂并贴靠右肩；画底桌面平躺银色门卡与双杯面包篮静置不变。
- **文学画面与动作表演**：（本镜严格零台词留白）借着起身的轻快劲头，爱弥斯毫不停顿地横跨半步，双手白手套一把欢快挽紧漂泊者的右臂，像只终于得逞的小猫似的把脑袋轻轻靠上他右肩，发出一丝满足的轻笑气声，眉眼弯弯地仰头望他；漂泊者低头与她目光相撞，唇角微不可察地柔和下来。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Chained directly from `s20` exact trimmed last frame (`chain_from_prev_last_frame: true`).
  - *Video Motion*：Flowing seamlessly from `s20` in one brisk, affectionate continuous movement, `163cm` Aemeath on `SCREEN-LEFT` glides half a pace closer, happily wraps both white-gloved hands snugly around `178cm` Male Rover's adjacent unbandaged bare-forearm RIGHT arm, and nestles her rose-pink head against his right shoulder while exchanging a sparkling fond look with him; Rover's outer white-bandaged LEFT forearm remains clearly visible on `SCREEN-RIGHT` as he relaxes his shoulder warmly, strictly zero spoken words.
- **台词与原生音效**：
  - *（硬门留白 · 严格 `0` 台词）*
  - `sfx_prompt`: `crisp cheerful rustle of starry ruffled sleeves linking snugly around jacket arm, soft contented happy breath`

#### `s22`｜垂眸约法三章·同盖一床被子【尾帧链 #2 孙镜｜经典金句 #8】
- **幕次 / 时长 / 转场**：Act 4 ｜ `target_duration: 5.5s` ｜ `transition_in: cut` ｜ **`chain_from_prev_last_frame: true`（无缝提取 `s21` 精确切点尾帧作为首帧！）**
- **空间与机位**：`apt_dining` ｜ `scene_angle: window_standing_medium`（`C10` · `32mm` 极微缓推）｜ `shot_size: medium` ｜ `continuity_refs: ["s21"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与站位锁（`blocking_axis`）**：无缝承接 `s21` 尾帧餐桌南侧窗前挽臂贴肩站位（`15cm` 半头身高差、爱弥斯挽漂泊者内侧无绷带右臂、漂泊者外侧左小臂缠白绷带配黑手套、正胸金铭牌吊坠及画底 `y=83.6%` 平躺银卡 100% 锁定）。摄影机极轻微缓推半寸，漂泊者低头垂眸看向靠在自己右肩上的爱弥斯，神色平静一本正经地立下约法三章。
- **道具与姿态连贯锁（`prop_state`）**：维持双人挽臂贴肩姿态；画底桌面 4 件套（含平躺银色门卡）静置不变。
- **文学画面与动作表演**：漂泊者垂下金琥珀色的眼眸，看着挂在自己右臂上得寸进尺的小家伙，故意板起三分认真的神色，用低沉平稳的嗓音慢条斯理地补上今晚不锁门的附加条款；爱弥斯仰着小脸眨巴着四角星芒大眼听他立规矩。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Chained directly from `s21` exact trimmed last frame (`chain_from_prev_last_frame: true`).
  - *Video Motion*：Continuing seamlessly from `s21` with a subtle gentle push-in, `178cm` Male Rover (outer white-bandaged LEFT forearm clearly visible on `SCREEN-RIGHT`, Aemeath clinging to his unbandaged RIGHT arm on `SCREEN-LEFT`) lowers his gaze toward Aemeath resting against his right shoulder and speaks his firm yet gentle bedtime rule in a calm, deadpan baritone while Aemeath blinks up at him attentively.
- **台词与原生音效**：
  - `speaker`: `rover`
  - `text`: `「不过只准盖同一条被子，不许乱动」` *(原味保留经典金句 #8)*（纯汉字 14 字｜含标点 15 字｜余量 +2.39s）
  - `emotion`: `calm, deadpan affectionate rule-setting tone, warm steady baritone hiding a tiny fond smile`
  - `sfx_prompt`: `subtle cloth shift as she stays nestled against his shoulder`

#### `s23`｜歪头狡黠反将·俏皮拉长尾音【经典金句 #9】
- **幕次 / 时长 / 转场**：Act 4 ｜ `target_duration: 4.7s`（收紧尾端发呆余量！）｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: window_standing_medium`（`C10` 推近窗前双人偏左爱弥斯近景特写）｜ `shot_size: close_up` ｜ `continuity_refs: ["s22"]`
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与站位锁（`blocking_axis`）**：窗前贴肩挽臂近景特写（重心在画面中左侧的爱弥斯，画面右侧带出漂泊者黑炭机能夹克右肩、金色铭牌吊坠侧缘及**卷袖无白绷带的右臂局部**；后景为冷雾灰纱帘晨光）。爱弥斯（`aemeath`，人物左太阳穴青白羽毛小发夹、高马尾左侧发光青白羽翼饰、胸口正中发光青蓝心形声痕清晰无镜像）双手白手套挽紧他右臂，俏皮歪头眨眼反将一军。
- **道具与姿态连贯锁（`prop_state`）**：爱弥斯白手套双手紧挽漂泊者无白绷带的右臂。
- **文学画面与动作表演**：听到“同一条被子”和“不许乱动”，爱弥斯耳根微红，眼底却瞬间闪过恶作剧得逞的狡黠星芒——她把下巴轻轻垫在挽着他右臂的手背上，故意歪起小脑袋俏皮眨了眨眼，拖长甜糯尾音反将一军，说完还得意地蹭了蹭他的手臂。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Close-up favoring Aemeath nestled against Male Rover's right shoulder (`window_standing_medium` close framing, soft `#8A96A3` cool mist-grey sheer curtain `5800K` morning daylight behind, ALL lamps OFF): on `SCREEN-LEFT/CENTER`, Aemeath (cyan-white feathered clip strictly on her left temple, glowing wing ornament on left side of ponytail, cyan heart mark centered on chest) hugs Rover's unbandaged bare-forearm RIGHT arm on `SCREEN-RIGHT`, tilting her head playfully with rosy cheeks and sparkling mischievous starry golden-amber eyes.
  - *Video Motion*：Hugging Male Rover's right arm snugly, Aemeath tilts her head with a cheeky, sparkling grin, winks playfully up at him as she draws out her sweet teasing reply on the final syllable, and gives his arm a tiny snug squeeze so there is zero static dead air.
- **台词与原生音效**：
  - `speaker`: `aemeath`
  - `text`: `「那我可不保证哦～」` *(原味保留经典金句 #9)*（纯汉字 7 字｜含标点 8 字｜余量 +3.14s）
  - `emotion`: `cheeky, sweet playful teasing drawl on the final syllable, sparkling mischievous girl charm`
  - `sfx_prompt`: `light playful shift of gloved hands hugging his arm tighter, tiny cheerful giggle breath`

#### `s24`｜无奈失笑兜底·温柔催吃早餐
- **幕次 / 时长 / 转场**：Act 4 ｜ `target_duration: 5.0s`（收紧节奏！）｜ `transition_in: cut` ｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: window_standing_medium`（`C10` 推近窗前双人偏右漂泊者近景特写，**严禁误用 `C09`！**）｜ `shot_size: close_up` ｜ `continuity_refs: ["s22"]`
- **出场角色**：`["rover", "aemeath"]`
- **180° 轴线与解剖学左臂严锁（`blocking_axis`）**：餐桌南侧窗前双人近景特写（重心在画面中右侧的漂泊者，左下前景带出挽着他右臂贴肩甜笑的爱弥斯玫瑰粉发顶与左太阳穴青白羽毛小发夹；后景为南向全景落地窗冷雾灰纱帘晨光）。漂泊者（`rover`，微乱黑短发、双耳小黑耳钉、正胸金色长方形铭牌吊坠）内侧右臂被爱弥斯紧挽（裸肤无白绷带），位于画面右侧前景的外侧**解剖学左小臂（严格缠绕白色绷带 + 黑色机能手套）**自然抬起，黑手套食指曲起隔空极轻地虚点了一下她翘起的小鼻尖方向，无奈失笑催她吃早餐。
- **道具与姿态连贯锁（`prop_state`）**：维持窗前挽臂贴肩站位；漂泊者左小臂白绷带清晰呈现于右侧前景。
- **文学画面与动作表演**：面对她明目张胆的“耍赖预告”，漂泊者怔了半秒，终究没忍住低头轻叹失笑，眼底漾开彻底纵容的温柔。他抬起外侧缠着白绷带的左手，曲起食指隔空轻轻虚点了一下她的小鼻子，温声把话题拉回桌上的牛角包与热牛奶。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Close-up favoring Male Rover in front of the south panoramic sheer curtains (`window_standing_medium` close framing, crisp `5800K` morning daylight behind, ALL lamps OFF): on `SCREEN-CENTER/RIGHT`, `178cm` Male Rover (messy black hair, black stud earrings, gold rectangular chest dog-tag, outer anatomical LEFT wrist/forearm wrapped in white cloth bandage with black tactical glove raised slightly in right foreground) looks down fondly at Aemeath leaning against his unbandaged right arm on `SCREEN-LEFT` (her rose-pink hair and left-temple cyan-white feather clip visible), his calm golden-amber eyes softening into a genuine warm smile.
  - *Video Motion*：Male Rover lets out a quiet, helplessly fond chuckle, shakes his head slightly, gives a gentle affectionate air-tap gesture toward her nose with his white-bandaged left forefinger, and speaks warmly while Aemeath beams happily beside his shoulder.
- **台词与原生音效**：
  - `speaker`: `rover`
  - `text`: `「拿你没办法，先吃早餐吧」`（纯汉字 10 字｜含标点 11 字｜余量 +2.78s）
  - `emotion`: `helpless, deeply fond soft chuckle warming into calm everyday tenderness`
  - `sfx_prompt`: `quiet warm exhale of a soft chuckle, faint rustle of tactical jacket sleeve`

#### `s25`｜双杯晨光余韵·被遗忘的万能门卡【全片收束全景｜硬门留白 `0` 台词】
- **幕次 / 时长 / 转场**：Act 4 ｜ `target_duration: 5.5s` ｜ `transition_in: cut`（尾端预留 `1.2s` 自然呼吸供后期平滑淡出）｜ `chain_from_prev_last_frame: false`
- **空间与机位**：`apt_dining` ｜ `scene_angle: master_wide`（`C07` · `(6.88m, 4.24m, z=1.42m)` · `24mm` 微俯 `-6.0°` 全景母本收束）｜ `shot_size: wide` ｜ `continuity_refs: ["s15"]`（**相机包含树铁律：收束广角母镜仅引同机位广角 `s15`，严禁引 `s22~s24` 中近景，确保全屋 2 把餐椅与桌面 4 件套比例 100% 稳定！**）
- **出场角色**：`["aemeath", "rover"]`
- **180° 轴线与全局道具/光影终态锁（`blocking_axis`）**：`7.24m` 开放式大横厅餐厅全景主机位极缓慢微拉远。全屋同套 `#8E99A4` 浅冷雾灰微肌理墙面、远左侧无隔墙现代客厅沙发边缘、左后翼墙柱两幅黑白极简画与**断电熄灭的三脚架灰罩落地灯**、顶部**断电关闭的餐厅吊灯**、以及 `#98A1AA` 冷雾灰岩板砖地面（`y=89.8%`）浑然一体；后方南向全景落地窗 `#8A96A3` 冷雾灰薄纱帘随清晨微风极轻浮动，窗外星炬学院调性未来学园都市晨雾天际线清澈舒展，`5800K` 东南晨光由左后斜洒在 `75cm` 深炭木餐桌与右侧西向实墙（`#A2ACB6` 受光面）上。前景桌面上整整齐齐静置着 **4 件套：【左：爱弥斯专属纯白陶瓷带柄小牛奶杯（`x=36.8%`）+ 中左：藤编牛角包面包篮（`x=46.3%`）+ 中右：被彻底遗忘平躺在桌面反射着晨光的拉丝银色万能门卡（`x=51.9%, y=67.6% <= 88%`）+ 右：漂泊者专属深炭灰哑光陶瓷咖啡杯（`x=64.6%`）】**（全屋严格仅 2 把木椅，严格零花瓶零绿植）；餐桌南侧落地窗前晨光里，`163cm` 爱弥斯挽着 `178cm` 漂泊者无白绷带的右臂（漂泊者外侧左小臂白绷带清晰，`15cm` 半头差和谐自然），两人相视浅笑，转身准备回到各自餐椅共进同居第三天的温暖早餐。
- **道具与姿态连贯锁（`prop_state`）**：桌面终态锁定为 **4 件套【左纯白小牛奶杯 + 中左藤编牛角包篮 + 中右平躺银色门卡 + 右深炭灰咖啡杯】**，零花瓶零绿植；全屋仅 2 把餐椅；全屋人工灯具 100% 关闭。
- **文学画面与动作表演**：（本镜严格零台词留白）镜头退回通透明朗的开放式阳光大横厅全景。冷雾灰薄纱帘在晨风里轻轻呼吸，深炭木餐桌上，一白一灰两只专属早餐杯守着香软牛角包，而那张原本用来“破门”的特制万能门卡安静地平躺在面包篮身旁，再也派不上用场；餐桌后方的晨光里，并肩相依的两人相视一笑，慢慢松开手准备各自落座吃早餐，把满屋清透暖意留给第三天的清晨。
- **关键帧/视频英文调度摘要（`keyframe & video cue`）**：
  - *Keyframe*：Wide establishing finale shot of the sunlit `#8E99A4` light cool mist-grey open-plan apartment dining hall (`master_wide`, `24mm` lens, `-6.0 deg` tilt, `#98A1AA` porcelain floor tiles cleanly visible to `y=89.8%` with zero foreground counter, airy open-plan sofa edge on far `SCREEN-LEFT` with ZERO dividing wall, two monochrome prints and UNLIT tripod floor lamp `OFF` at back-left pier, ALL indoor lamps 100% OFF, crisp `5800K` south-east morning sunlight slanting from back-left through `#8A96A3` cool mist-grey sheer curtains overlooking a misty futuristic academy-city skyline onto tabletop and solid right wall): on the `75cm` matte dark charcoal-wood dining table (with STRICTLY ONLY TWO wooden chairs and zero vase/plants) sit ONLY the small pure white ceramic handled milk mug on left (`x=36.8%`), woven croissant bread basket in center-left (`x=46.3%`), the forgotten sleek silver master keycard lying flat right beside the basket catching morning light (`x=51.9%, y=67.6% <= 88%`), and the deep charcoal-grey matte ceramic coffee mug on right (`x=64.6%`); standing behind the south side of the table, `163cm` Aemeath links her hands warmly around `178cm` Male Rover's unbandaged right arm (Rover's outer white-bandaged left forearm visible on right, `15cm` half-head height difference) sharing a quiet fond smile.
  - *Video Motion*：Very slow, gentle cinematic pull-back across the sunlit dark charcoal-wood tabletop framing the white milk mug, croissant basket, forgotten flat silver keycard, and dark grey coffee mug; behind the table in front of the south windows, Aemeath and Male Rover exchange a warm fond glance and turn gently toward their respective left and right chairs to sit down for breakfast while the cool mist-grey sheer curtains sway faintly in the morning breeze, strictly zero spoken words.
- **台词与原生音效**：
  - *（硬门留白 · 严格 `0` 台词）*
  - `sfx_prompt`: `gentle morning breeze brushing sheer window curtain, soft quiet footsteps beside wooden dining table, peaceful sunlit room tone`

---

## 七、首席编剧 Rev 2 跨岗终审定版自检签字单（Screenwriter Sign-off）

1. **建筑空间、门向与色卡光路 100% 同步 [day03_v21_floorplan.md](file:///D:/Flow/templates/wuwa_aemeath_demo/episodes/day03_v21_floorplan.md)（Rev 2）**：
   - 全屋面积精确锁定建面 **`97.87㎡`** / 套内净 **`80.57㎡`**（含 `7.24m` 无隔墙开放式客餐大横厅 `33.30㎡`、北向明厨 `8.21㎡`、三段式干湿分离明卫 `4.37㎡`、长廊 `3.16m`、主卧 `17.23㎡`、次卧带衣柜 `11.36㎡`）；正式场景 ID 唯一锁定 **`apt_foyer / apt_corridor / apt_dining`**；
   - 全屋色卡统一升级为高漫反射率**浅冷雾灰墙面 `#8E99A4`（受光 `#A2ACB6`、暗部 `#727D88`，`LRV ≈ 32%`）+ `#98A1AA` 岩板砖 + `60mm` `#22262A` 踢脚线**，人工灯具 100% 关闭；严格执行清晨 `07:30–08:30` **东南晨光由左后南窗斜射向桌面与右侧西实墙**，清零“左墙日晒硬光斑 / 客餐厅中置实心隔断墙 / 玄关侧墙高气窗”全部违建穿帮词；
   - 入户防盗门统一**东合页向北外开 `35cm`**（`s01` 门内向外轻推、`s05` 门外顺手轻推闭合）；主卧门镜像翻转统一**东合页向南内开、西沿（`SCREEN-RIGHT`）装黑晶刷卡锁与哑光银把手**。
2. **10 机位 25 镜唯一归属与方位纠偏 100% 闭环**：
   - 彻底清零已废止的旧玄关锁面特写机位 ID（全文 `0` 残留）；`C01(s01,s06)`、`C02(s02,s03,s05)`、`C03(s04)`、`C06(s07)`、`C05(s08)`、`C04(s09)`、`C07(s10,s14,s15,s17,s25)`、`C08(s11,s13,s16,s18,s19)`、`C09(仅 s12)`、`C10(s20~s24)` 与平面图 JSON 100% 一一对应；
   - 全面修正 `s09`“靠近北侧镜头”、餐厅“右后方敞开门洞连通走廊”、`s14`“沿餐桌靠窗南侧绕行”、Act 4“站立于餐桌南侧落地窗前”全部方位描述。
3. **早餐双杯道具、喜剧节奏、称呼规范与 `120.0s` 公式 100% 达标**：
   - `s01` 规范改为「爱弥斯，你要的外援送到啦！」；`s07~s09` 补齐轻科幻中二破门与嘴硬狡辩对白，并与 `s10` 静搭杯旁盯视破功无缝咬合；餐桌全程守恒【左纯白小牛奶杯 + 中左牛角包篮 +（`s15+` 平躺银卡）+ 右深炭灰咖啡杯】且零端杯动作；
   - 收紧 `s20(4.3s)`、`s21(4.3s)`、`s23(4.7s)`、`s24(5.0s)`，25 镜原始总长精确等于 **`120.0s`**（成片净长 **`119.1s`**），18 句对白余量 `+1.93s ~ +3.14s` 全过 `+1.80s` 优选线，9 句经典金句一字不差，`s21` & `s25` 严格 `0` 台词，全片零音乐污染词。
