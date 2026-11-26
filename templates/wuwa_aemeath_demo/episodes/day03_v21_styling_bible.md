# 《Day 3｜角色造型、妆造与 3渲2 视觉定妆圣经（Styling, Grooming & 3D-to-2D NPR Visual Bible）》

- **剧组版本**：Flow Film Studio v2.2 · Native 9:16 Vertical Short-Drama Edition (`1080×1920`)
- **签发部门**：造型与服化道指导（Lead Character Stylist — Hair, Makeup & Costume Director）
- **适用剧集**：`day03_v21_9x16`（同居第三天清晨 `07:30 AM` · `#8E99A4` 浅冷雾灰极简高层阳光公寓）
- **核心定妆架构（五位一体铁律）**：
  1. **`skowt.cc` / 鸣潮官方联动与实机资产基因**（锚定角色辨识度、不对称视觉符号与二游潮流细节）
  2. **《鸣潮》正统「3渲2（3D-to-2D NPR）CG 级」过场渲染**（对齐 `aemeath_ref_01/02` 与 `rover_ref_01/02` 硬边赛璐璐二分光影 + 极细彩色轮廓线）
  3. **实机 7.5–8 头身纤细写实二次元 3D 骨架锁**（爱弥斯 `163cm / 7.5头身`、琳奈 `165cm / 7.8头身`、男漂泊者 `178cm / 7.8头身`，严守 `15cm` 半头差，零大头娃娃、零塑料 PVC）
  4. **`ai-pose-gallery/costumes` 无头廓形二创「鸣潮化（WuWa-ized）」改造**（严禁照搬现实淘宝毛衣/OL腋下包/职场黑丝！仅提取剪裁层次，注入角色专属色板、声痕窗口与机能小配饰）
  5. **`ai-pose-gallery/poses` SFW 3D 体积深度姿势无冲突复核**（全片 25 镜动作—道具—口型零打架、零穿模）

> **【关于 `skowt.cc` 资产检索的合规说明】**：实时脚本请求 `https://skowt.cc/games/wuthering-waves` 时，该站点返回 Cloudflare 反爬验证门禁（`__cf_chl_tk`）。严格遵循安全合规准则，本组未做任何绕过门禁操作，而是直接整合总制片人提供的 `skowt.cc`《鸣潮》× 必胜客官方联动琳奈便服原图及本地已归档官方 `skowt` / 模之屋 / 实机资产，去文字、去外卖包装、去重型武器后统一精裁归档至 `D:\Flow\templates\wuwa_aemeath_demo\assets\skowt_official\`（共 11 张净版资产），实现 100% 闭环落地；若后续需补充其他 `skowt.cc` 图卡，由制片人在可见浏览器直接另存即可无缝挂载。

---

## Part 1｜诊断复盘：标杆原图 vs 今日试拍样片（`s01` / `s09` / `s14`）病灶拆解

### 1.1 为什么今日试片偏「写实 3D（UE5 Metahuman / VRChat 质感）」，丢失了《鸣潮》3渲2 CG 美感？

全量比对《鸣潮》参考视频标杆帧（`assets/aemeath_ref_01.png`、`aemeath_ref_02.png`、`rover_ref_01.png`、`rover_ref_02.png`）与今日试片（`output/day03_v21_9x16/keyframes/day03_v21__s01_s.png`、`s09_s.png`、`s14_s.png`），定位到 **2 处提示词级致命误导** 与 **4 项画面症状**：

| 维度 | 《鸣潮》3渲2 CG 标杆原图（`aemeath_ref_01/02`、`rover_ref_01/02`） | 今日反面教材试片（`s01_s` / `s09_s` / `s14_s`） | 根因定位（Prompt 病灶） |
| :--- | :--- | :--- | :--- |
| **光影断层（Shading）** | **刀锋级赛璐璐硬边二分阴影（Hard-edged two-tone cel terminator）**：如 `rover_ref_01/02` 鼻梁、颧骨与下颌处亮部（`#FCE5D8`）与暗部（`#D5AE9E`）呈干脆利落的几何折线切分；`aemeath_ref_01` 额前刘海投影为锐利色块，零灰脏渐变。 | `s01_s` 爱弥斯后颈耳廓、`s09_s` 漂泊者面颊呈现连续柔和的写实 3D 次表面散射（SSS）肉感渐变与环境光遮蔽（AO）软阴影，像写实韩游/欧美 3D 人偶。 | 原 `series.yaml` 的 `negative_guidance` 误写了 **`no 2D flat anime cel-shading`**，直接杀死了 3渲2 的灵魂赛璐璐二分光影！ |
| **轮廓线稿（Linework）** | **0.8–1.2px 极细彩色内轮廓线（Colored NPR micro-outlines）**：爱弥斯用深酒红/暖褐细线（`#5E2428`）勾勒发束、眼睑、鼻尖与唇角；漂泊者用深炭褐细线（`#2B2220`）勾勒下颌线、立领接缝与发片。 | 轮廓完全依赖 3D 几何体体积转折，缺失二次元手绘级微线稿收边，五官与衣领边缘发软发肉。 | 原 `art_style` 写了 `ZERO outlines` 却未补充 `ultra-fine colored NPR anime contour linework`，导致模型彻底放弃二次元勾线。 |
| **面料与材质（Shaders）** | **纯净二次元平涂色块 + 1–2px 锐利晨光边缘光（Clean flat-matte NPR cloth + razor rim light）**：`rover_ref_02` 炭黑外衣与灰立领平滑干净，靠冷白高光细边塑造高级感，零毛孔噪点。 | `s01_s`/`s09_s` 爱弥斯开衫出现真实粗毛线编织绒毛噪点与内衣蕾丝凹凸贴图；`s09_s`/`s14_s` 漂泊者皮衣浮现写实牛皮纹理、金属做旧反光与棉卫衣褶皱。 | 原 `art_style` 强行要求 **`physically-based 3D PBR shaders... matte stitched leather... subtle woven cloth textures`**，把模型推向写实物理材质渲染。 |
| **发丝渲染（Hair）** | **成束扁平带状发片（Grouped cel-shaded hair ribbons）**：发丝聚合成干净利落的二次元大片面，内部仅用细深色分股线与单道克制丝绸高光带表现体积。 | `s01_s` 爱弥斯高马尾与琳奈碎发出现大量单根写实 3D 发卡丝（hair-card strands）噪点，失去二游清爽感。 | `layered 3D volumetric hair strands with fine anisotropic sheen` 触发了写实 3D 引擎毛发系统。 |

---

### 1.2 为什么全员服化道严重割裂、路人化且破坏同居清晨戏剧信念感？

1. **全剧最大割裂——「女穿淘宝软毛衣、男挂大腿枪套与战斗皮手套」的跨次元同框灾难（`s09_s`、`s14_s`）**：
   - 故事设定在**同居第三天清晨 `07:30 AM` 的极简阳光公寓主卧门外与早餐桌前**（桌上摆着热牛奶、牛角包篮与黑咖啡）。
   - 然而 `s09_s.png` 与 `s14_s.png` 中，男漂泊者竟穿着**全套野外战斗短款机甲皮衣、双手严严实实戴着黑色战术皮手套、腰间绑着硕大的银色 `DOC` 金属装甲腰封与黄银终端盒、右大腿还捆着双排插扣战术枪套**！在自家吃牛角包、摸女友头发时全副武装戴战术手套，与身旁穿针织开衫的爱弥斯完全不在同一个世界与场合。
2. **爱弥斯原 `SPR-0063` 穿搭的三大审美硬伤（三次元土气 + 色温浑浊 + 跨镜丝袜穿帮）**：
   - **色温打架**：`SPR-0063` 的燕麦暖米黄（`#DDD4C3`）在 `#8E99A4` 浅冷雾灰未来感公寓与爱弥斯冷调玫瑰粉发（`#F38EA8`）、冰青光环/心形声痕（`#58F0FF`）之间显得灰黄陈旧，毫无「星炬学院虚拟歌姬“飞行雪绒”」的轻盈星辉感。
   - **材质显俗且触发写实毛线噪点**：粗罗纹针织开衫 + 低胸法式内衣风蕾丝吊带在 `s09_s.png` 中显得过于三次元网红/内衣化，丢失了二游女主的清透灵动。
   - **未裁切原卡引发跨镜穿帮**：原图 `c_SPR0063_cream_cardigan.png` 下半身画有白色长筒袜与粉色尖头高跟鞋，导致 `s01_s.png` 爱弥斯裸腿，到了 `s09_s.png` 突然自己长出一双白色蕾丝边大腿袜，连续性直接崩盘！
3. **琳奈原 `SUM-0231` 穿搭的路人化与职场包违和（`s01_s`）**：
   - 琳奈的人设是星炬学院最飒爽张扬的**飙车/轮滑/涂鸦潮酷辣妹**。对比总制片人给出的 `skowt.cc`《鸣潮》× 必胜客官方联动便服（短款徽章机车夹克 + 黑色荷叶边骨线短背心 + 绿色银骷髅头腰带 + 白色铆钉牛仔短裙 + 银色 `Δ` 机能腰包 + 叮咚咚挂件），`s01_s.png` 里的鼠灰色普通连帽卫衣 + 职场透肉黑丝连裤袜 + **三次元女白领黑色腋下皮包**显得极度平庸路人，完全抹杀了她的二游潮牌辣妹张力。

---

## Part 2｜鸣潮官方「3渲2（3D-to-2D NPR）CG 级」渲染铁律

### 2.1 核心美学定义：「3D 实机修长骨相 × 2D 赛璐璐刀锋光影」

- **骨相层（3D Bone Rig — 严禁退化）**：100% 锁死《鸣潮》实机 **7.5–8 头身纤细写实二次元骨架**（精巧立体小头、修长脖颈、自然平展肩线；178cm 男漂泊者与 163cm 爱弥斯严守 **15cm 半头身高差**），彻底杜绝 5.5–6 头身传统萌系大头娃娃与五官扁平塌陷。
- **皮相与着色层（2D NPR Cel Shader — 本次核心整改）**：废除写实 UE5 PBR 皮革毛孔、毛线绒毛与连续肉感 SSS 阴影，全面切换为 **Kuro Games《鸣潮》剧情 CG 级非真实感渲染（3D-to-2D Cel-Shaded NPR）**：
  1. **硬边二分赛璐璐光影（Razor-Sharp Binary Cel Shading）**：面部、颈部与衣褶采用清晰硬朗的二分明暗交界线（1-step cel shadow terminator），刘海在额头、鼻梁与上颊投下刀刻般锐利的几何色块阴影（如 `aemeath_ref_01`、`rover_ref_02`）。
  2. **0.8–1.2px 极细彩色轮廓线（Ultra-Fine Colored Contour Linework）**：严禁粗黑美漫墨线，采用与固有色同色系的深调极细线稿（暖肤色用深玫瑰褐 `#5B2E31`，黑发与深炭衣用深炭褐 `#241E1E`，白衣与冰青配饰用冷钢蓝灰 `#5B6E82`）精准收束下颌、鼻尖小折线、眼睑与衣领结构线。
  3. **宝石星芒多层二次元眼瞳（Jewel-Like Multi-Layer Anime Iris）**：高对比度清透虹膜渐变 + 清晰几何瞳孔（爱弥斯四角星芒瞳孔）+ 锐利纯白高光点，杜绝写实玻璃眼球浑浊反光。
  4. **二次元平涂顺滑面料 + 刀锋晨光轮廓光（Smooth Matte Cel-Fabric + 1.5px Sunlit Rim Light）**：所有衣物呈现干净平滑的赛璐璐色块与利落折线衣褶（零针织毛躁感、零皮革颗粒感），受 5800K 东南晨光照射侧勾勒 `1–2px` 清亮冷白金边缘高光。

### 2.2 可直接写入 `series.yaml` 的终版 `visual_style` 规范

```yaml
visual_style:
  art_style: >-
    Authentic Wuthering Waves (Kuro Games) 3D-to-2D NPR (Non-Photorealistic Rendering) anime CG
    cutscene aesthetic — seamlessly uniting true slender 7.5-to-8-head in-game 3D character bone
    proportions (small refined sculpted head, slender graceful neck, natural shoulder width matching
    attached in-game 3D sheets; STRICTLY NEVER chibi or oversized bobblehead!) with crisp 2D anime
    cel-shaded rendering matching aemeath_ref_01 and rover_ref_02: razor-sharp two-tone binary
    cel-shading terminators on skin and clothing (clean flat-lit warm porcelain highlights #FCEAE3
    stepping crisply into clean sculpted cel-shadow shapes #D6B4AC with ZERO muddy photorealistic
    SSS gradients), sharp geometric hair-bang cast shadows across forehead, nose bridge, and upper
    cheeks, ultra-fine 1px colored anime contour linework (#5A2B2E on warm skin/pink hair, #231F20
    on dark garments, #5C7088 on white/cyan trims — NEVER thick black comic ink), grouped silky
    2D-style anime hair ribbons with a single clean specular halo band (ZERO stray photorealistic
    3D hair-fiber noise), jewel-clear multi-layered anime eyes with crisp white specular highlights,
    smooth cel-shaded matte anime fabrics with crisp graphic fold lines (ZERO fuzzy sweater yarn
    grain, ZERO realistic leather pores), razor-thin 1.5px 5800K morning sunlight rim-light tracing
    hair silhouettes and collars, and clean cinematic shallow depth-of-field bokeh
  aspect_ratio: "9:16"
  negative_guidance: >-
    no photorealistic 3D PBR skin, no Unreal Engine Metahuman realism, no VRChat or Daz3D doll look,
    no fuzzy knit sweater yarn noise, no realistic cowhide leather pores, no soft airbrushed 3D
    ambient occlusion skin shading, no stray realistic hair fibers, no bobblehead, no oversized head,
    no chibi proportions, no glossy plastic PVC sheen, no oily skin, no thick black comic outlines,
    no combat holsters indoors, no tactical gloves at breakfast, no office handbag, no sheer office
    pantyhose, no mirrored asymmetrical accessories, no game UI icons, no background music, no
    singing, no subtitles, no watermark, no deformed fingers
```

### 2.3 单镜 Prompt 挂载锚点短语（`anchor_notes`）

> 在每镜 `keyframe_prompt` 末尾统一挂载以下 3渲2 风格锁短语（替代原先的 `UE5 3DCG PBR` 描述）：
> `"Rendered in authentic Wuthering Waves 3D-to-2D NPR cel-shaded anime CG style (matching aemeath_ref_01 & rover_ref_02): true 7.5-to-8-head slender proportions, crisp hard-edged two-tone cel shadows, ultra-fine colored anime linework, smooth matte cel-shaded fabrics, and razor-thin 5800K sunlit rim light."`

---

## Part 3｜三主角正式定妆卡（唯一最优主方案 + 备选说明）

### 3.0 顶层服化道战略拍板

- **正式拍板主方案（方案 A 升级版｜`skowt.cc` 官方联动设计语言 × `costumes` 净版廓形深度「鸣潮化」轻日常统一体系）**：
  - **核心逻辑**：清晨 `07:30 AM` 公寓内，**爱弥斯（`aemeath_home`）**与**男漂泊者（`rover_home`）**同处轻盈、干净、松弛且 100% 保留《鸣潮》轻科幻角色锚点的「晨间同居轻常服」语境；门外送卡的**琳奈（`lynae_casual`）**直接吸收《鸣潮》× 必胜客官方联动便服的机车短夹克、骨线短背心、银骷髅头绿腰带、白铆钉短裙与银黑 `Δ` 机能小腰包基因，形成「户内清透温馨 × 门外潮酷飒爽」的顶级二游视觉对比。
- **备选方案说明（方案 B｜全员星炬学院官方校服版 `aemeath_school` + `rover_school`）**：
  - 本地 `skowt_official/aemeath_school_clean.png` 与 `rover_school_clean.png` 还原度极高，**强烈推荐用于后续「星炬学院教室/玻璃连廊/逃课篇」剧集**；但在《Day 3 清晨 07:30 AM 刚睡醒主卧门口抓包 & 约法三章盖同一床被子》中，若两人一早在家穿全套双排扣学院礼服西装与领带蝴蝶结，会削弱清晨同居的私密松弛感与宿命甜感，且爱弥斯校服为披肩直发 + 高领黑衬衫，会遮挡胸口发光青蓝心形声痕与标志性高马尾青光弧。故 **Day 3 唯一正式主方案锁定下方「鸣潮化清晨轻常服体系」**。

---

### 3.1 爱弥斯（`aemeath_home`）正式定妆卡 ——「星辉晨羽 · Snowfluff Morning Breeze」

#### （1）参考图挂载矩阵（均已下载精裁并经肉眼终审通过）
- **主廓形参考（去项链/去手包/去黑丝高跟净版无头卡）**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\01_aemeath_main_SUM0106_clean_silhouette.png`（源自 `gia-anime-SUM-0106`，提取「微透珠光白轻纱短款开领罩衫 + 星空深海蓝平口抹胸内搭 + 白与冰青双色拼接百褶短裙」廓形，完美契合飞行雪绒原设白/深蓝/冰青色板，且平滑梭织面料天然适配 3渲2 赛璐璐折线！）
- **官方头部、发饰与心形声痕真值锚点**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\ingame_3d\aemeath_3d_face.png`
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\skowt_official\aemeath_skowt_head_chestmark_anchor.png`
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\aemeath_ref_01.png`（3渲2 赛璐璐脸部光影标杆）
- **备选甜美廓形参考（若后续集需一字领荷叶边换装）**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\02_aemeath_alt_SPR0045_clean_silhouette.png`（`SPR-0045` 去项链去手包净版）
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\03_aemeath_layer_SPR0148_clean_silhouette.png`（`SPR-0148` 冰蓝轻夹克层次参考）

#### （2）单品拆解与「鸣潮化（WuWa-ized）」二创改造细节
1. **外搭罩衫**：**微透珠光雪白轻纱短款立领开衫罩衣（Translucent Pearl-White Voile Cropped Open Shirt-Bolero）**——利落立翻领敞开穿着，微蓬灯笼长袖收干净宽白袖口；**鸣潮化锚点 ①**：左胸衣襟别一枚精致的**香槟金四角星金属徽针（Gold Four-Point Star Pin）**（直接呼应原战斗服左胸杯四角星徽）；袖口边缘饰 `1px` 淡冰青与细金星轨嵌线，彻底告别毛衣绒毛噪点。
2. **内搭上衣**：**星空深海蓝修身平口短抹胸（Starry Midnight-Navy Fitted Strapless Bodice Top）**——采用干净利落的赛璐璐哑光深海军蓝（零三次元繁琐内衣蕾丝！），平直柔和的领口在锁骨与上胸留出充足纯净皮肤区，确保正胸中央的**发光青蓝色心形共鸣声痕（Glowing Crystalline Cyan Heart Resonance Mark）100% 完整外露、绝不遮挡**；颈间搭配一条极简纤细的**白金双色星辉细颈带（Slim White-Gold Choker Ribbon）**承接原设领部视觉重心。
3. **下装短裙**：**珠光白与冰青蓝双色风琴百褶短裙（Two-Tone Pearl-White & Ice-Cyan Box-Pleated Mini-Skirt）**——高腰纯白腰封，外褶珠光白、内褶清透冰青蓝；**鸣潮化锚点 ②**：腰封**人物左侧**点缀一枚金色小星扣与垂落的**淡青半透明短丝带（Asymmetrical Pale-Cyan Mini Ribbon Streamer）**。
4. **手部与居家下肢锁**：**双手 100% 自然纤细裸手**（仅双腕或左腕可带极细淡青微光细环，**严禁戴白色战斗手套或厚重分离袖套**）；双腿为清爽自然裸腿（全身镜若带到脚踝则为纯白罗纹短袜配浅粉白软底居家拖鞋，**严禁黑丝/白丝长筒袜与高跟鞋**）。

#### （3）专属色板（Hex Palette）
| 部位 | 颜色名称 | Hex 色值 | 赛璐璐暗部色值 |
| :--- | :--- | :--- | :--- |
| 发色主调 | 晨曦玫瑰粉（Silky Rose-Pink） | `#F28FA8` | `#C86882` |
| 头饰/声痕发光 | 星辉冰青（Luminous Starlight Cyan） | `#5CF2FF` | `#35B8D6` |
| 外搭与外百褶 | 珠光雪白（Pearl Snow-White） | `#F5F8FC` | `#D5DFEC` |
| 内搭抹胸 | 星空深海蓝（Starry Midnight-Navy） | `#253655` | `#172238` |
| 百褶内衬褶 | 清透冰湖蓝（Ice-Blue Pleat Accent） | `#A6D4F0` | `#7DAED0` |
| 金属星徽点缀 | 香槟星金（Champagne Star-Gold） | `#E5C578` | `#B59248` |

#### （4）非对称硬锁与去战斗冗余清单
- **非对称硬锁（严禁镜像）**：
  - 人物**解剖学左太阳穴**（正视画面右侧）：青白羽毛小发夹（`small cyan-white feathered hair clip`）；右太阳穴 100% 干净裸露。
  - 高马尾**人物左侧**：高耸发光青白羽翼饰 + 纤细竖向发光青色光弧（`slender vertical luminous cyan ponytail halo-arc`）。
  - 外搭**人物左胸襟**：微型金色四角星徽针；裙腰**人物左侧**：金色小圆星扣配淡青短丝带。
  - **正胸锁骨下方居中**：发光青蓝色晶体心形声痕（100% 无遮挡可见）。
- **去战斗/去现实冗余清单**：❌ 摘除白手套与分离式星空长袖套；❌ 卸除热熔迅刀；❌ 禁用 `SPR-0063` 粗毛线开衫、法式内衣蕾丝、珍珠项链、粉色手提包、白色长筒丝袜与高跟鞋。

#### （5）可直接写入 `series.yaml` 的终版英文定义（`aemeath_home`）
```yaml
  aemeath_home:
    id: "aemeath_home"
    name: "爱弥斯"
    height_cm: 163
    canonical_cv: "王雅欣（鸣潮官方中配）"
    asymmetry_lock: >-
      small cyan-white feathered hair clip STRICTLY on character's LEFT temple (viewer's right when
      facing camera, right temple 100% bare); tall glowing cyan-white wing ornament strictly on
      character's LEFT side of her slender vertical luminous cyan ponytail halo-arc; tiny gold
      four-point star pin on her LEFT shirt-bolero lapel and gold star button with short pale-cyan
      ribbon tab on her LEFT skirt waist; glowing crystalline cyan heart resonance mark cleanly
      VISIBLE centered on upper chest above the strapless navy top; natural slender bare hands with
      ZERO combat gloves; true 7.5-head slender anime proportions in 3D-to-2D NPR cel-shading; NEVER mirror
    appearance: >-
      young anime woman (Aemeath from Wuthering Waves, rendered in authentic 3D-to-2D NPR cel-shaded
      anime CG style with slender 7.5-head proportions, small delicate face, crisp two-tone binary
      cel shadows, and ultra-fine colored anime linework) with long silky rose-pink hair (#F28FA8)
      in a high flowing ponytail framed by her slender vertical luminous cyan halo-arc (#5CF2FF) with
      a tall glowing cyan-white wing ornament strictly on her left side and a small cyan-white
      feathered clip strictly on her left temple, jewel-like golden-amber eyes with crisp white
      four-point starlight pupils, slim white-and-gold ribbon choker, and glowing crystalline cyan
      heart resonance mark clearly visible centered on her bare upper chest; dressed in her WuWa-ized
      "Snowfluff Morning Breeze" casual apartment outfit (adapted from clean silhouette 01_SUM0106):
      an open translucent pearl-white (#F5F8FC) cropped voile shirt-bolero with airy lantern sleeves,
      crisp white cuffs edged in fine cyan-gold trim, and a tiny gold four-point star pin on her left
      lapel, layered over a clean smooth matte starry midnight-navy (#253655) strapless fitted bodice
      top (ZERO lingerie lace, ZERO fuzzy knit yarn), paired with a high-waisted two-tone pearl-white
      and ice-blue (#A6D4F0) box-pleated mini-skirt accented with a gold star button on the left waist,
      natural slender bare hands and bare legs indoors (strictly NO combat gloves, NO thigh stockings,
      NO heels, NO handbag, NO weapon)
```

---

### 3.2 男漂泊者（`rover_home`）正式定妆卡 ——「拉海洛晨间轻便装 · Lahai-Roi Morning Lounge Casual」

#### （1）参考图挂载矩阵（均已去武器/去枪套精裁并经肉眼终审通过）
- **去武装实机上身结构与立领铭牌真值锚点**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\06_rover_wuwa_dearmed_anchor.png`（同步存于 `skowt_official/rover_3d_dearmed_chest_up.png`，精准裁切于胸口以上，**100% 剔除 `DOC` 装甲腰封、黑皮手套与大腿枪套**，避免原全身三视图污染清晨居家镜头！）
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\skowt_official\rover_skowt_collar_dogtag_anchor.png`
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\ingame_3d\rover_3d_face.png`
- **3渲2 晨光开领夹克与赛璐璐光影标杆**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\05_rover_3to2_casual_collar_jacket.png`（精裁自 `rover_ref_02.png`，锁定 3渲2 哑光炭黑开领、灰白金扣立领与 1.5px 晨光冷白轮廓边）

#### （2）单品拆解与「去战斗冗余」改造细节
1. **外搭便装**：**深炭黑哑光极简轻休闲开领短夹克/立领开衫（Minimalist Matte Charcoal-Black Unbuttoned Casual Overshirt-Jacket）**——保留 `rover_ref_02` 标志性的利落立翻领与肩部廓形，但改为自然垂顺及腰长度、无束缚敞开穿着，袖口轻松折卷至小臂中段露出浅冷灰翻边；左前襟保留低调暗银灰声波纹刺绣，**彻底移除原战斗皮衣的厚重立体弹匣胸袋、肩部武装绊带、腹部束甲短摆与写实牛皮颗粒**，采用顺滑干净的 3渲2 哑光赛璐璐斜纹布面。
2. **核心身份内搭（100% 保留）**：**浅冷雾灰金边半高领修身打底衫（Pale Cool-Grey Mock-Turtleneck Inner Shirt `#CFD6DF` with Crisp Gold Collar Clasp `#E2BE6B`）** + **正胸垂挂金色长方形铭牌吊坠（Gold Rectangular Dog-Tag Pendant）**——确保观众 0.1 秒一眼认出男漂泊者！
3. **手部与左腕非对称锚点（关键升级）**：**双手 100% 自然修长裸手（彻底摘除黑色战术皮手套！）**，骨节分明干净温暖，完美契合清晨喝咖啡（`s10/s12`）、抽走门卡揉爱弥斯发顶（`s15`）与宠溺虚点鼻尖（`s24`）；同时**仅在解剖学左腕保留一圈干净利落的白色棉质窄护腕绷带 + 暗紫晶细绳手链**，**解剖学右小臂与右手腕 100% 裸肤零绷带**——既彻底解除重甲感，又 100% 兼容全片 14 个镜头的左右臂防镜像硬锁！
4. **居家下装（彻底去武装）**：**深炭岩灰极简直筒垂感休闲长裤（Clean Matte Dark-Slate Straight-Leg Lounge Trousers `#2A2E35`）**，配极简哑光黑窄织带腰带——**100% 摘除 `DOC` 巨型银色装甲腰封、黄银终端方盒、腰侧垂穗挂袋与右大腿双排插扣战术枪套**！

#### （3）专属色板（Hex Palette）
| 部位 | 颜色名称 | Hex 色值 | 赛璐璐暗部色值 |
| :--- | :--- | :--- | :--- |
| 发色与耳钉 | 鸦羽纯黑（Jet-Black Hair & Studs） | `#1A1D22` | `#0E1014` |
| 瞳色主调 | 沉金琥珀（Calm Golden-Amber） | `#E6B44C` | `#9E7224` |
| 外搭开领便装 | 哑光深炭黑（Matte Charcoal-Black） | `#23272E` | `#15181D` |
| 立领内搭与翻袖 | 冷雾浅银灰（Pale Cool Mist-Grey） | `#CFD6DF` | `#A4B0BE` |
| 领扣与铭牌吊坠 | 暗哑香槟金（Brushed Relic Gold） | `#E2BE6B` | `#A8863B` |
| 左腕绷带与紫晶 | 纯白护腕 / 暗紫晶（Crisp White / Violet Gem） | `#F2F5F8` / `#7C62B8` | `#C9D2DC` / `#4E3B7A` |

#### （4）可直接写入 `series.yaml` 的终版英文定义（替换本集 `rover` 或新增 `rover_home`）
```yaml
  rover_home:
    id: "rover_home"
    name: "漂泊者"
    height_cm: 178
    canonical_cv: "马洋（鸣潮官方中配）"
    asymmetry_lock: >-
      clean narrow white cloth wrist-wrap and subtle purple-crystal cord bracelet STRICTLY ONLY on
      character's anatomical LEFT wrist; rolled pale-grey sleeve cuff on anatomical RIGHT forearm
      showing 100% bare unbandaged skin and bare wrist; BOTH hands are 100% CLEAN NATURAL BARE HANDS
      with STRICTLY ZERO black combat gloves; small black stud earrings on both ears; thin low black
      rat-tail with gold clasp at nape; gold rectangular dog-tag centered on chest; tall 7.8-head
      3D-to-2D NPR anime proportions (15cm taller than 163cm Aemeath); NEVER swap arms
    appearance: >-
      handsome young anime man (Male Rover from Wuthering Waves, rendered in authentic 3D-to-2D NPR
      cel-shaded anime CG style matching rover_ref_01 and rover_ref_02 with tall 7.8-head slender
      proportions, sharp sculpted jawline, crisp binary two-tone cel shadows, and ultra-fine colored
      anime linework) with layered messy jet-black short hair (#1A1D22) and thin low black nape
      rat-tail with gold clasp, calm deep golden-amber eyes (#E6B44C), small black stud earrings on
      both ears; dressed for relaxed morning apartment cohabitation in his de-armed "Lahai-Roi
      Morning Lounge Casual" outfit: an unbuttoned waist-length minimalist matte charcoal-black
      (#23272E) smooth cel-shaded casual overshirt-jacket with clean lapel lines, subtle dark-grey
      tonal wave motif, and sleeves casually cuffed to mid-forearm with pale-grey lining (ZERO bulky
      tactical ammo pockets, ZERO cowhide leather grain), layered over his iconic pale cool-grey
      (#CFD6DF) mock-turtleneck inner top with metallic gold collar clasp (#E2BE6B) and hanging gold
      rectangular chest dog-tag pendant, clean tailored matte dark-slate (#2A2E35) straight-leg
      casual lounge trousers with a simple flat matte-black belt, and natural bare hands with a neat
      white wrist-wrap and purple-gem bracelet strictly on his left wrist ONLY (STRICTLY ZERO combat
      gloves, ZERO DOC armor belt, ZERO waist pouches, ZERO thigh gun holsters, ZERO sword)
```
> **【联动分镜微调提示】**：主制作组更新本集时，请同步将 `s08/s09/s10/s12/s14/s15/s17/s20/s21/s22/s24` 描述中的 `"black tactical glove / black-gloved hand"` 统一替换为 `"clean natural bare hand (with neat white wrist-wrap strictly on his left wrist ONLY)"`，彻底根除早餐戴皮手套摸头的违和感。

---

### 3.3 琳奈（`lynae_casual`）正式定妆卡 ——「星炬街头外援潮装 · Startorch Street-Collab Casual」

#### （1）参考图挂载矩阵（官方必胜客联动净版 × 无头廓形精裁）
- **核心官方联动设计母本（`skowt.cc`《鸣潮》× 必胜客官方联动琳奈便服去字/去外卖盒精裁版）**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\07_lynae_wuwa_pizzahut_garment_crop.png`（同步存于 `skowt_official/lynae_pizzahut_core_garment_crop.png` 与完整全身净版 `skowt_official/lynae_pizzahut_collab_full_clean.png`）
- **夹克+抹胸+高腰短裙无头比例参考**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\04_lynae_layer_SPR0150_clean_silhouette.png`（`SPR-0150` 去手包去高跟净版比例卡）
- **实机头部、骷髅发夹、青星耳环与颈挂耳机真值锚点**：
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\ingame_3d\lynae_3d_face.png`
  - `D:\Flow\templates\wuwa_aemeath_demo\assets\skowt_official\lynae_official_sheet.png`

#### （2）单品拆解与「官方必胜客联动便服 → 星炬晨间送卡态」精准转化
1. **头部与标志性配饰（100% 锁死实机高辨识度）**：香槟白金长发挑染薄荷青绿发尾（`#EFE2C6` → `#72E8C6`），保留实机招牌的**人物左太阳穴白色小骷髅发夹**、**左侧编发环配青黑飘带**、**双耳发光青色四角星吊坠耳环（`#58F3FF`，左耳配两枚黑色小耳骨环）**及**颈挂银黑金属大耳机**（注：不采用遮挡刘海的餐饮宽发带，确保与 `lynae_3d_face.png` 及剧本 `s01/s02/s05` 验收标准 100% 严丝合缝）。
2. **外搭短夹克（源自 `07_lynae_wuwa_pizzahut_garment_crop` 机车短夹克版型）**：**利落露腰短款街头机车拉链夹克（Cropped Street Moto-Zip Jacket）**——主推**「极地白拼幻彩薄荷青（Optic-White `#F2F6FA` with Electro-Mint `#68E6C5` piping & silver asymmetrical zip）」**配色，与 `#8E99A4` 冷雾灰玄关门缝 6000K 冷白光高级呼应，且不抢前景爱弥斯玫瑰粉发的暖色焦点；**左翻领完整保留必胜客联动同款三枚潮流街头搪瓷小徽章（青星章、涂鸦笑脸章、几何三角章）**！（*备选配色注记：若总制片人希望 1:1 复刻必胜客联动原图红衣视觉冲击，仅需将夹克主色 Hex 切换为联动绯红 `#C8373D` 配白羊羔绒领边，其余版型配饰完全一致*）。
3. **内搭短上衣（100% 复刻联动款）**：**哑光黑修身骨线短款抹胸背心，下摆镶一圈清脆纯白微荷叶边（Fitted Matte-Black Corset-Seamed Crop Camisole `#1E2025` with Crisp White Micro-Frill Hem）**，微露健康紧致少女腰线，潮酷俏皮且 100% SFW。
4. **高腰短裙与灵魂腰带（100% 复刻联动款）**：**高腰纯白银色微铆钉毛边牛仔 A 字超短裙（High-Waisted Optic-White Micro-Studded Raw-Hem Denim Mini-Skirt `#F4F6F9`）**，腰间系**森薄荷绿皮带配立体雕刻「银色骷髅头金属腰带扣」（Forest-Mint Leather Belt `#3D7A68` with Sculpted Silver Skull Buckle）**——上下双骷髅（左鬓骷髅夹 + 腰间银骷髅扣）形成绝妙二游设计呼应！
5. **机能小挂包与挂件（彻底取代 `SUM-0231` 路人 OL 黑皮包！）**：采用必胜客联动原图同款——**银黑拼色硬壳迷你机能斜挎/腕挂小包（Compact Metallic-Silver & Matte-Black Startorch Tech Mini-Pouch with Geometric `Δ` Emblem）**，包扣挂着彩色星星串珠与琳奈专属信物**发光冰蓝「叮咚咚」小方块挂饰（Glowing Ice-Blue Cube "Ding-Dong-Dong" Charm）**！在 `s01/s02/s05` 中由人物左手轻拎/轻扶于腰胯侧，右手从中抽出银色特改万能门卡，人设契合度满分！下肢为清爽青春裸腿（清晨跑腿态，**彻底废除 `SUM-0231` 老气写实黑丝连裤袜**）。

#### （3）专属色板（Hex Palette）
| 部位 | 颜色名称 | Hex 色值 | 赛璐璐暗部色值 |
| :--- | :--- | :--- | :--- |
| 发色主调 / 挑染发尾 | 香槟白金 / 薄荷青绿 | `#EFE2C6` / `#72E8C6` | `#C7B693` / `#47B596` |
| 瞳色 / 眼尾红妆 | 电光紫蓝 / 绯红挑尾 | `#7C6BFF` / `#D94854` | `#4A3CB8` / `#9E2B36` |
| 街头机车短夹克（主推） | 极地白拼幻彩薄荷青（*联动红备选 `#C8373D`*） | `#F2F6FA` + `#68E6C5` | `#CFD9E5` + `#42B395` |
| 骨线修身内搭 | 曜石哑光黑配纯白荷叶边 | `#1E2025` + `#F7FAFC` | `#111317` + `#D4DCE6` |
| 铆钉短裙与骷髅腰带 | 纯白银铆钉 / 森薄荷绿皮带 + 亮银扣 | `#F4F6F9` / `#3D7A68` + `#DCE3EC` | `#D0D7E2` / `#265245` |
| 机能小包与叮咚咚挂件 | 钛银黑 `Δ` 硬壳包 + 发光冰青方块 | `#D6DEE8` + `#58F3FF` | `#9AA6B5` + `#2EB5CC` |

#### （4）可直接写入 `series.yaml` 的终版英文定义（`lynae_casual`）
```yaml
  lynae_casual:
    id: "lynae_casual"
    name: "琳奈"
    height_cm: 165
    canonical_cv: "朱婧（鸣潮官方中配）"
    asymmetry_lock: >-
      cute white skull hair clip STRICTLY on character's LEFT temple; braided side hair loop on her
      LEFT side; glowing cyan four-point star dangle earrings on both ears (with two tiny black ear
      cuffs on LEFT ear); street enamel pins on her LEFT moto-jacket lapel; compact metallic-silver
      and black geometric-Delta tech mini-pouch with glowing ice-blue cube charm held/slung on her
      LEFT side; chunky silver-black headphones around neck; tall slender 7.8-head 3D-to-2D NPR
      anime proportions; NEVER mirror
    appearance: >-
      stylish young anime woman (Lynae from Wuthering Waves, rendered in authentic 3D-to-2D NPR
      cel-shaded anime CG style with tall slender 7.8-head proportions, sharp expressive face, crisp
      two-tone binary cel shadows, and ultra-fine colored anime linework) with long champagne-blonde
      hair (#EFE2C6) tinted mint-green (#72E8C6) at the tips, braided side loop on her left side,
      cute white skull hair clip strictly on her left temple, vibrant violet-blue eyes (#7C6BFF)
      with signature crimson lower-lash tail accents, glowing cyan four-point star dangle earrings
      (plus two tiny black ear cuffs on left ear), and chunky metallic silver-black headphones
      resting around her neck; dressed in her official WuWa-collab-inspired "Startorch Street-Collab
      Casual" outfit (adapted from 07_lynae_wuwa_pizzahut_garment_crop): a crisp cropped optic-white
      and electro-mint (#F2F6FA / #68E6C5) street moto-zip jacket decorated with playful enamel
      street badges on the left lapel, worn open over a fitted matte-black (#1E2025) corset-seamed
      crop camisole with a crisp white micro-frill bottom hem, paired with a high-waisted white
      micro-studded raw-hem denim mini-skirt belted with a forest-mint leather belt featuring a
      sculpted silver skull buckle, carrying a compact metallic-silver and black hard-shell tech
      mini-pouch with a geometric triangle emblem and dangling glowing cyan "Ding-Dong-Dong" cube
      charm in her left hand, clean bare legs (strictly NO plain mouse-grey hoodie, NO office lady
      leather handbag, NO sheer black office pantyhose)
```

---

## Part 4｜角色妆造与微表情规范（Makeup, Eye Speculars & 4-Tier Blush System）

### 4.1 三主角眼妆、瞳孔星芒高光与睫毛规范

| 角色 | 虹膜结构与色阶（3渲2 标准） | 高光点与瞳孔几何锁 | 眼线与上下睫毛妆造 |
| :--- | :--- | :--- | :--- |
| **爱弥斯（`aemeath_home`）** | 上半暗琥珀棕红（`#6B2D22`）过渡至下半透亮暖金橙（`#FFCA58`），底部边缘带半月形晶亮柠檬金反光槽（严守 `aemeath_ref_01.png` 宝石通透感）。 | **核心灵魂锁**：瞳孔正中为锐利纯白/淡金**四角星芒（4-point starlight pupil）**；左上方配 1 枚饱满圆白主高光点，右下缘配 1 枚针尖副高光。 | 深酒红暖棕（`#4A1E24`）加粗上眼线，眼尾自然微扬并分出 2 簇精致飞挑睫毛；下眼睑画 4–5 根清晰分簇细睫毛，下眼睑卧蚕处晕染极淡蜜桃珊瑚粉。 |
| **男漂泊者（`rover_home`）** | 上缘深炭褐阴影压暗（占虹膜上 1/3，营造沉稳内敛感），中下缘呈清透冷金琥珀色（`#E5BA54`），瞳仁深黑锐利（严守 `rover_ref_01/02`）。 | 克制单点高光：仅在受光侧上缘保留 **1 枚干净利落的小椭圆冷白高光点**，严禁少女漫碎钻多高光污染男主冷峻气质。 | 利落窄双折线 + 炭黑硬朗内眼线（零浓妆感），剑眉眉尾干净收尖，配合额前黑碎发投下的硬边几何阴影强化立体骨相。 |
| **琳奈（`lynae_casual`）** | 上半深紫罗兰（`#4D3BB5`）渐变至下半清亮电光冰蓝紫（`#8F88FF`），瞳孔呈亮紫深色菱圆核（严守 `lynae_3d_face.png`）。 | 灵动双星点高光：主圆白高光点旁伴随 1 枚微小十字星点高光，眨眼（`s05`）时单侧上眼睑呈俏皮上弯弧线配飞扬眼尾睫毛。 | **标志性辣妹红妆锁**：上眼尾拉出利落猫眼挑线，**外眼角下眼睑至眼尾必须保留《鸣潮》原设鲜明绯红/珊瑚红眼影挑抹（`#D94854` crimson lower-lash accent）**！ |

### 4.2 四档情绪腮红分级表（4-Tier NPR Blush System）

> **3渲2 腮红铁律**：严禁写实皮肤毛细血管斑驳红血丝！统一采用干净清透的二次元柔边椭圆晕染（Level 3/4 可叠加 2–3 道极细 `0.8px` 二次元灵动暖粉斜线，但绝不遮挡五官结构）。

| 等级 | 档位名称 | 视觉表现与覆盖范围 | 标准色值（Hex） | 绑定镜号（`day03_v21_9x16`） | 英文 Prompt 注入词 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Lv.1** | **常态微粉**（Natural Morning Tint） | 仅在苹果肌外侧与下眼睑下方极轻微扫过一层清透晨间血色（不透明度 `15%–20%`），耳尖维持正常瓷白肤色。 | `#F7C6C2` | `s01, s02, s06, s07`（爱弥斯/琳奈）；漂泊者全片保持 `0%–8%` 干净冷白暖瓷肤色 | `subtle natural morning peach-pink cheek tint` |
| **Lv.2** | **得意 / 促狭轻红**（Smug & Playful Rosy Glow） | 双颊苹果肌浮现饱满清甜的珊瑚玫瑰粉晕（不透明度 `35%–45%`），配合弯月笑眼或小狐狸扬下巴坏笑。 | `#F59CA9` | `s04, s05, s10, s11, s13, s20, s21, s23, s25` | `warm cheerful coral-rose anime blush across upper cheeks` |
| **Lv.3** | **抓包 / 鼓腮爆红**（Caught Red-Handed / Pouty Flush） | 从鼻梁中段横向贯通双侧脸颊的高饱和蜜桃绯红（不透明度 `65%–75%`），`s09` 抓包慌张与 `s16` 鼓腮抗议时耳廓边缘同步泛红。 | `#F06D7E` | `s09`（主卧门前抓现行）、`s16`（鼓腮喊失眠） | `vivid flustered rose-crimson anime blush across cheeks and nose bridge` |
| **Lv.4** | **贴耳绝杀·耳尖绯红**（Climax Ear-Tip Crimson Bloom） | **全片最高甜度高光锁**：绯红热浪从下眼睑卧蚕一路蔓延至双颊、颈侧与**裸露的左/右耳尖（Ear-tip crimson glow，不透明度 `80%–85%`）**，伴随星芒瞳孔骤然放大与微张唇瓣水光！ | `#EB576B`（颊）+ `#E86475`（耳尖） | `s18`（漂泊者齐平贴耳低语“谁说今晚要锁门了？”）、`s19`（惊喜确认“你不许反悔哦！”） | `intense heart-fluttering crimson anime blush blooming across cheeks all the way to glowing red ear tips` |

### 4.3 唇妆与发丝光泽规范

- **唇色与高光锁**：
  - **爱弥斯**：严格对齐 `aemeath_ref_01.png`——清透樱桃珊瑚水光唇（`#EC8B94`），上唇唇峰柔和微翘，**下唇受光侧点缀 2 粒微型纯白椭圆形水光点（tiny crisp white anime lip-gloss dots）**，严禁涂满写实猪油嘴唇彩！
  - **男漂泊者**：干净哑光自然淡血色薄唇（`#DFA89E`），用 `1px` 深暖褐分段细线勾勒唇缝（嘴角微留白不死封），零唇彩反光。
  - **琳奈**：元气蜜桃粉亮泽唇（`#F28599`）；`s01` 吹出的粉色泡泡糖必须呈**半透明赛璐璐柔粉球体（`#FFA8C5` 配 1 枚清晰月牙白高光）**，直径控制在 `3.5–4.5cm`（严禁过大遮挡鼻梁与左脸骷髅发夹！）。
- **发丝光泽锁**：
  - 全员采用**二次元带状成束发片 + 单道弧形天使环柔白/同色系浅亮高光带（Single clean cel-band hair highlight）**：爱弥斯粉发高光为浅樱白 `#FFE3EC`；漂泊者黑发高光为冷青灰白 `#586370`；琳奈香槟金发高光为奶油亮白 `#FFFDF5`。**严禁渲染毛躁分叉的单根写实毛发丝！**

---

## Part 5｜全片 25 镜 `ai-pose-gallery/poses` SFW 3D 深度姿势复核与防冲突总表

### 5.1 原版 v2.1 姿势挂载的四大穿模/冲突隐患排雷（必改项！）

经逐张肉眼审看 `assets/poses/img/depth_*.png` 全部 3D 体积深度图，发现原脚本存在 4 处高危姿势污染，已在下方复核表中全面修正：
1. **【高危性别骨架污染】原 `s08 / s12 / s14 / s20` 将 `depth_full_single_P015_diag.png` 挂载给了男漂泊者**：实看 `depth_full_single_P015_diag.png` 为**明显丰胸细腰顶胯单手叉腰的女性 3D 人台**！喂给男主极易导致漂泊者腰臀女性化扭曲或无故叉腰，且与 `s12` 坐姿完全冲突！**整改指令**：男漂泊者单人镜（`s08/s12/s24`）**严禁挂载女性 3D 深度人台图**，改由 `06_rover_wuwa_dearmed_anchor.png` + 精准文本骨骼描述控制；双人同框镜（`s14/s20`）若挂载 `P015` 必须在 Prompt 明确声明仅引导左侧女主起身姿态或直接免挂。
2. **【手势—道具冲突】原 `s06` 挂载了 `depth_upper80v2_P010_diag.png`（食指竖立抵住嘴唇“嘘”）**：而 `s06` 剧本要求爱弥斯**双手在胸腰间捧着银色万能门卡偷瞄**！挂载 `P010` 会导致多出一只抵嘴手指或门卡悬空畸变。**整改指令**：`s06` 改挂双手抱胸收拢态 `depth_upper80v2_P017_diag.png`（或免挂纯文本双掌捧卡）。
3. **【手势—挽臂冲突】原 `s23` 挂载了 `depth_upper80v2_P011_diag.png`（右手横举遮单眼比 V、左手叉腰）**：而 `s23` 剧本要求爱弥斯**双手紧挽漂泊者右臂贴肩歪头眨眼**！挂载 `P011` 极易拉脱挽臂手部甚至长出第三只比 V 手。**整改指令**：`s23` **严禁挂载 `P011`**，直接继承 `s20` 连续性并锁定双手紧挽右臂。
4. **【手势挡口型风险】`s19` 挂载的 `depth_upper80v2_P016_diag.png`（双手合十拜托）**：原深度图指尖正对嘴唇中央，而 `s19` 有高情绪台词（“真、真的吗？！你不许反悔哦！”）。**整改指令**：保留 `P016` 肩臂收拢兴奋动态，但必须在 Prompt 中强制将合十双掌高度下压至 **`y=58%–68%`（锁骨心形声痕下方）**，100% 让出嘴部口型与下巴！

### 5.2 全片 25 镜（`s01`–`s25`）SFW 3D 深度姿势与服化道具复核总表

> **路径基准**：已缓存本地路径均为 `D:\Flow\templates\wuwa_aemeath_demo\assets\poses\img\<文件名>`；新增推荐的纯 SFW 标准系坐姿图可按需从 `https://ai-pose-depth-gallery.pages.dev/img/<文件名>` 拉取（严格限定 `全身单人・标准系` 与 `上半身单人・可爱系`，100% 零 NSFW）。

| 镜号 | 场次与景别 | 出场定妆角色 | 推荐 SFW `depth_*.png` 姿势编号 | 复核状态与防穿模 / 防道具冲突执行要点 |
| :--- | :--- | :--- | :--- | :--- |
| **`s01`** | 玄关门缝 · 过肩中景 | `aemeath_home` + `lynae_casual` | 免挂单人深度图（双人前景过肩构图） | 挂载 `01_aemeath_main_SUM0106` + `07_lynae_wuwa_pizzahut`；左前景爱弥斯背右肩（右鬓裸露无发夹），门缝内琳奈前倾吹 `3.5cm` 小粉泡泡糖，左手轻扶银黑 `Δ` 机能迷你包（带发光冰蓝叮咚咚挂件）。 |
| **`s02`** | 玄关门缝 · 胸上特写 | `lynae_casual` | `depth_upper80v2_P005_diag.png`（可爱系·辣妹斜倾肩线） | **通过（需约束手指）**：借用 `P005` 俏皮歪头与耸肩辣妹动势，将原比 V 右手在文本中明确改为**拇指与食指捏住 `8.56×5.4cm` 拉丝银门卡举于右锁骨侧（`y=48%–56%`）**，绝不挡嘴，左手扶腰侧 `Δ` 机能小包。 |
| **`s03`** | 玄关门缝 · 手部微距 | `aemeath_home` + `lynae_casual` | 免挂（纯手部微距特写） | **零人脸锁**：右上伸入琳奈裸右手（极地白拼薄荷青机车夹克袖口），左下伸入爱弥斯双裸手（微透珠光白轻纱宽袖口镶细冰青金边），凌空交接银卡，严禁触碰防盗门锁。 |
| **`s04`** | 玄关室内 · 胸上反打 | `aemeath_home` | `depth_upper80v2_P017_diag.png`（可爱系·抱胸害羞欢喜） | **通过**：完美贴合双裸手将银色门卡宝贝地捧在正胸发光青蓝心形声痕下方（`y=56%–66%`）；3/4 朝右，近镜头右鬓干净裸露，左鬓羽夹与马尾左羽翼饰严格在画面右侧。 |
| **`s05`** | 玄关门缝 · 胸上特写 | `lynae_casual` | `depth_upper80v2_P021_diag.png`（可爱系·俏皮敬礼告别） | **通过（手位微调）**：银卡已退场；琳奈俏皮左眼眨眼（wink），右手在额侧/胸侧做潇洒双指敬礼告别后顺势推外开门扇闭合，左腕稳挂银黑 `Δ` 机能小包。 |
| **`s06`** | 玄关室内 · 腰上中近景 | `aemeath_home` | **改挂 `depth_upper80v2_P017_diag.png` 或免挂**（❌ **严禁再用原 `P010` 抵唇图**） | **已排雷修正**：剔除 `P010` 食指抵嘴干扰，确保爱弥斯双手在胸腰高度稳捧银卡、含笑低眸朝画面左侧走廊踮脚潜行，左鬓羽夹与左襟金星徽清晰朝向镜头。 |
| **`s07`** | 主卧门锁 · 胸上近景 | `aemeath_home` | `depth_full_single_P069_diag.png`（标准系·前倾仰望） | **通过**：借用 `P069` 俏皮前倾探身弧度，裸右手捏银卡距浅冷鸽灰主卧门右沿黑晶锁 `2cm`，触发青蓝环形扫描光映亮四角星芒瞳孔，高马尾弧顶稳居 `y=12%–18%` 零削顶。 |
| **`s08`** | 走廊抓包 · 胸上特写 | `rover_home` | **免挂女体 `P015`**（❌ **严禁挂载女体叉腰人台**；直挂 `06_rover_wuwa_dearmed_anchor` + `05_rover_3to2_collar`） | **已排雷修正**：男主单人胸上特写，沉稳挑单眉垂眸；近镜头外侧解剖学右小臂卷袖裸肤零绷带，内侧解剖学左腕缠窄白绷带+紫晶细链，**双手自然裸手零黑手套**，灰立领金扣与金铭牌吊坠锐利。 |
| **`s09`** | 主卧门前 · 双人中景 | `rover_home` + `aemeath_home` | `depth_full_single_P017_diag.png`（标准系·回眸顾盼，仅引导右侧爱弥斯） | **通过（明确角色归属）**：Prompt 写明 `P017` 仅引导右侧受惊回头的爱弥斯（Lv.3 抓包爆红脸、裸手慌忙将银卡藏向珠光白/冰青百褶裙身后）；左侧 178cm 漂泊者穿深炭黑开领轻便装+深炭灰直筒裤（零枪套零装甲腰封！），保持 `15cm` 半头身高差。 |
| **`s10`** | 餐桌晨光 · 过肩中景 | `aemeath_home` + `rover_home` | 免挂（跨餐桌过肩坐姿；可选 `depth_full_single_P079_diag` 坐姿微扭） | 右下前景漂泊者**左腕白绷带+干净裸左手**静搭深炭灰咖啡杯旁桌沿（严禁端杯、零黑皮手套）；对面爱弥斯穿珠光白轻纱罩衫+深海蓝平口内搭，正胸青蓝心形声痕清晰，心虚破功憋笑。 |
| **`s11`** | 餐桌晨光 · 女主特写 | `aemeath_home` | 免挂（纯表情扬下巴小狐狸特写） | 双手仍藏桌沿下未亮卡；扬下巴得意坏笑（Lv.2 珊瑚粉腮红），5800K 纱帘晨光在粉发与微透白轻纱肩线勾出 `1.5px` 清亮轮廓光。 |
| **`s12`** | 西实墙反打 · 男主特写 | `rover_home` | **免挂女体 `P015`**（❌ **严禁给坐姿男主挂站姿女体图**） | **已排雷修正**：唯一 `west_wall_v` 无窗浅冷雾灰受光实墙反打；观众右侧近镜头为漂泊者**缠窄白绷带解剖左腕 + 自然裸左手**轻搭深灰咖啡杯旁桌面（零手套！），观众左侧解剖右臂裸肤零绷带。 |
| **`s13`** | 餐桌晨光 · 亮卡特写 | `aemeath_home` | 免挂（继承 `s11` 机位，双裸手举卡） | 爱弥斯微透白袖口伸出双裸手，将 `8.56×5.4cm` 拉丝银卡神气举在右锁骨侧（`y=46%–58%`），100% 避开嘴部口型与胸口青蓝心形声痕。 |
| **`s14`** | 绕桌停步 · 尾帧链源 #1 | `aemeath_home` + `rover_home` | **免挂女体 `P015`**（双人立坐同框，靠精确构图锁控制） | **反瞬移源头帧**：左椅坐姿爱弥斯仰头举银卡；右侧 178cm 漂泊者穿深炭黑开领便装+深炭灰休闲长裤（零大腿枪套！）停步椅畔，**切点尾帧双裸手自然垂于身侧，严禁提前触卡或摸头**！ |
| **`s15`** | 温柔抽卡摸头 · 链子 #1 | `aemeath_home` + `rover_home` | 尾帧链直承 `s14`（`chain_from_prev_last_frame: true`） | **无手套温柔暴击升级**：第 1 拍漂泊者用近桌侧**白绷带左腕裸手**抽走银卡平放于面包篮右侧桌面；第 2 拍用靠窗侧**无绷带温暖裸右手**轻柔抚摸爱弥斯粉发顶（双臂零交叉）。 |
| **`s16`** | 餐桌晨光 · 鼓腮抗议 | `aemeath_home` | `depth_upper80v2_P006_diag.png`（可爱系·握拳撒娇） | **通过（手位下移锁）**：借用 `P006` 双手握小拳头萌态，但将双拳下移轻抵在深炭木桌沿（不挡鼓起的气鼓鼓 Lv.3 绯红脸颊），画底清晰同框白牛奶杯、牛角包篮与平躺银卡。 |
| **`s17`** | 撑桌俯身 · 双人中景 | `aemeath_home` + `rover_home` | 免挂（继承 `s14` 空间，双人物理俯身过渡） | 漂泊者**白绷带左腕裸手**轻撑桌沿、**无绷带右裸手**扶左椅背缓缓俯身，深炭黑休闲夹克衣摆与金色长方形铭牌吊坠自然垂落，视线拉平至与坐姿爱弥斯齐平。 |
| **`s18`** | 齐平贴耳 · 全片高光特写 | `aemeath_home` + `rover_home` | 免挂（85mm 双人齐平大特写） | **Lv.4 耳尖绯红名场面**：共享水平眼线 `y=38%–42%`，漂泊者薄唇与爱弥斯左耳保持 **12cm 晨光透空缝隙**（零穿模接吻）；爱弥斯星芒瞳孔放大，绯红从双颊一路漫染至左耳尖！ |
| **`s19`** | 心动暴击 · 女主独白特写 | `aemeath_home` | `depth_upper80v2_P016_diag.png`（可爱系·双手合十） | **通过（强制防挡嘴锁）**：Lv.4 满脸绯红至耳尖；双裸手激动交握合十严格限定在 **`y=58%–68%` 正胸心形声痕下方**，100% 露出嘴唇开合口型。 |
| **`s20`** | 轻快起身 · 尾帧链源 #2 | `aemeath_home` + `rover_home` | **免挂女体 `P015`**（双人窗前并立） | **反瞬移源头帧**：爱弥斯（珠光白轻纱罩衫+深海蓝抹胸+白冰青百褶短裙）轻快起身立于漂泊者右侧身旁（画面左侧），严守 **15cm 半头身高差**；**尾帧双裸手收于胸前，严禁提前挽臂**！ |
| **`s21`** | 挽右臂贴肩 · 链子 #2 | `aemeath_home` + `rover_home` | 尾帧链直承 `s20`（0 台词纯动作呼吸镜） | 爱弥斯横跨半步，双裸手欢快紧挽漂泊者内侧**无白绷带右臂**并歪头甜笑靠上他深炭黑便装右肩；漂泊者右侧前景外侧**白绷带左腕+自然裸左手**清晰外露。 |
| **`s22`** | 约法三章 · 链孙 #2 | `aemeath_home` + `rover_home` | 尾帧链直承 `s21`（缓慢微推） | 维持挽右臂贴肩站姿与画底 4 件套（含平躺银卡）零跳变；漂泊者垂眸一本正经立下“只准盖同一条被子”规矩，爱弥斯仰脸星瞳眨眼倾听。 |
| **`s23`** | 狡黠眨眼反将 · 近景特写 | `aemeath_home` + `rover_home` | **免挂 `P011`**（❌ **严禁挂载遮眼比 V 图 `P011`**） | **已排雷修正**：剔除 `P011` 防多手/松手穿帮！爱弥斯双裸手继续紧抱漂泊者无绷带右臂，歪头俏皮单眼 wink 拉长尾音“那我可不保证哦～”并顺势轻蹭收紧手臂。 |
| **`s24`** | 宠溺虚点鼻尖 · 近景特写 | `rover_home` + `aemeath_home` | 免挂（锁死南窗冷雾灰纱帘逆光背景） | 漂泊者无奈宠溺失笑，前景外侧抬起**缠窄白绷带左腕 + 温暖自然裸左手食指**朝左下靠肩的爱弥斯鼻尖方向轻轻虚点（彻底告别僵硬黑皮手套戳脸！）。 |
| **`s25`** | 晨光遗忘门卡 · 终镜全景 | `aemeath_home` + `rover_home` | 免挂（继承 `s20` 双焦点收束构图，0 台词） | 上方纱帘晨光中两人穿着高度协调统一的「鸣潮晨间轻常服」挽臂相视浅笑（真实 15cm 半头差）；下方深炭木桌面清晰同框白牛奶杯、牛角包篮、**被彻底遗忘反射晨光的拉丝银门卡**与深灰咖啡杯。 |

---

## 附录｜本圣经签发与精裁归档资产核验清单

### A. `assets/costumes/stylist_picks/`（7 张无头/去武装净版终选图，全部经肉眼终审）
1. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\01_aemeath_main_SUM0106_clean_silhouette.png` — **【爱弥斯正式主方案廓形】** 去项链/去手包/去丝袜高跟无痕净版（珠光白微透短开衫 + 星空深海蓝抹胸 + 白冰青双色百褶短裙）
2. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\02_aemeath_alt_SPR0045_clean_silhouette.png` — **【爱弥斯备选甜美款廓形】** 去珍珠项链/去链条包无痕净版（雪白一字领荷叶边上衣 + 冰薄荷双排金扣百褶裙裤）
3. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\03_aemeath_layer_SPR0148_clean_silhouette.png` — **【爱弥斯轻夹克叠穿参考】** 去项链/去手包无痕净版（冰蓝短外套 + 薄荷内搭 + 冰蓝百褶裙裤）
4. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\04_lynae_layer_SPR0150_clean_silhouette.png` — **【琳奈短夹克比例参考】** 去项链/去手包/去高跟无痕净版（薄荷短夹克 + 修身短吊带 + 高腰百褶短裙）
5. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\05_rover_3to2_casual_collar_jacket.png` — **【男漂泊者 3渲2 开领便装与光影标杆】** 精裁自 `rover_ref_02.png`（锁定硬边赛璐璐二分阴影、炭黑开领与灰白金扣立领）
6. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\06_rover_wuwa_dearmed_anchor.png` — **【男漂泊者去武装上身实机锚点】** 精裁自 `rover_3d_turnaround.png` 胸口以上（保留 7.8 头身头肩比、黑耳钉、灰金立领与金铭牌吊坠，100% 剔除 `DOC` 装甲腰封、黑手套与腿部枪套）
7. `D:\Flow\templates\wuwa_aemeath_demo\assets\costumes\stylist_picks\07_lynae_wuwa_pizzahut_garment_crop.png` — **【琳奈官方必胜客联动核心服饰精裁】** 精裁自 `skowt.cc` 官方联动图躯干裙装区（100% 保留街头徽章短夹克、黑底白荷叶边骨线短背心、森绿银骷髅头腰带、白铆钉短裙与银色 `Δ` 机能腰包，剔除披萨盒与购物袋）

### B. `assets/skowt_official/`（11 张官方联动与实机去杂净版参考库）
- `lynae_pizzahut_collab_full_clean.png` / `lynae_pizzahut_collab_outfit_detail.png` / `lynae_pizzahut_core_garment_crop.png` / `lynae_official_sheet.png`
- `aemeath_skowt_official_art.png` / `aemeath_skowt_head_chestmark_anchor.png` / `aemeath_school_clean.png`
- `rover_skowt_official_art.png` / `rover_skowt_collar_dogtag_anchor.png` / `rover_3d_dearmed_chest_up.png` / `rover_school_clean.png`
