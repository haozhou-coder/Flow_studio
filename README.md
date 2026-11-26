# Flow Studio —— Google Flow 自媒体 AI 动画全流程自动化引擎

面向二次元/剧情向短视频创作者，利用你个人 Google 账号的 **Google Flow（Nano Banana 2.1 + Omni 1.2 Flash / Veo 3.1）套餐额度**，实现从「系列设定 → 分镜剧本 → 高一致性出图/出视频（原生中文对白与音效）→ FFmpeg 电影感剪辑压制（电影黑边 + BGM 自动闪避 + 中文字幕）」的全流程自动化。

已于 **2026-11-23** 对接真实 `https://flow.google.com`（Google AI ULTRA）完成实机页面校准，支持 **T3 Code 内置浏览器 (`--backend t3`)** 与 **本机独立 Chrome CDP (`--backend cdp`)** 双驱动（默认 `--backend auto` 自动识别）。

## 目录结构

```text
D:\Flow\
├── launch_chrome.bat / .ps1          # 脱离 T3 独立批跑时一键启动本机 Chrome（CDP 9222，登录持久化）
├── config\
│   ├── flow_selectors.yaml           # 已实机校准的 Google Flow 页面选择器（中英文兼容）
│   └── llm.example.env               # 可选：自动生成分镜剧本的 LLM API 配置模板
├── flow_studio\
│   ├── models.py                     # 系列/角色/场景/分镜/后期数据结构（Pydantic v2）
│   ├── script_gen.py                 # 英文分镜 Prompt 编译器 + 可选 Gemini/OpenAI 剧本生成器
│   ├── browser\
│   │   ├── transport.py              # 双后端浏览器传输层（Playwright CDP + T3 内置预览浏览器）
│   │   ├── cdp.py                    # Chrome CDP 启动与登录态检测
│   │   ├── inspector.py              # Google Flow 实时 DOM 探测工具
│   │   └── flow_driver.py            # Nano Banana 2.1 + Omni 1.2 Flash / Veo 3.1 自动化引擎
│   ├── media\
│   │   ├── ffmpeg_utils.py           # 视频分析、去黑边抽帧、尾帧提取（镜头衔接）
│   │   ├── subtitles.py              # ASS/SRT 字幕生成（白字黑边，精准贴合电影黑边上方）
│   │   └── composer.py               # FFmpeg 后期合成（裁切拼接、电影黑边、BGM侧链闪避、字幕压制）
│   ├── pipeline.py                   # 断点续跑编排器（keyframes / videos / compose / all）
│   └── cli.py                        # 命令行入口（flow-studio）
└── templates\wuwa_aemeath_demo\      # 对标《Day 2｜爱弥斯被禁一起睡一周》的系列与 Day 3 模板
```

## 常用命令（均使用项目内置环境 `D:\Flow\.venv\Scripts\flow-studio.exe`）

### 1. 分析参考视频 / 一键提取角色与场景参考帧（自动去黑边）
```powershell
D:\Flow\.venv\Scripts\flow-studio.exe probe "D:\Flow\Day 2｜爱弥斯被禁一起睡一周发生的变化 鸣潮 ai动画 爱弥斯 恋爱 甜.mp4"
D:\Flow\.venv\Scripts\flow-studio.exe extract-refs "D:\Flow\Day 2｜爱弥斯被禁一起睡一周发生的变化 鸣潮 ai动画 爱弥斯 恋爱 甜.mp4" -o "D:\Flow\templates\wuwa_aemeath_demo\assets" -t "37.0,1.4,3.0,27.0"
```

### 2. 编写或生成分镜剧本并预演（不消耗点数）
- **方式 A（推荐，零 API 费）**：编辑 [day03_demo.yaml](templates/wuwa_aemeath_demo/episodes/day03_demo.yaml)，或直接在对话里让我根据创意生成新集数 YAML。
- **方式 B（LLM API 自动出剧本）**：复制 `config\llm.example.env` 为 `.env` 并填入 Key 后运行：
  ```powershell
  D:\Flow\.venv\Scripts\flow-studio.exe script --series templates\wuwa_aemeath_demo\series.yaml --episode-id day04 --premise "爱弥斯假装感冒骗漂泊者照顾自己" -o templates\wuwa_aemeath_demo\episodes\day04.yaml
  ```
- 预演分镜与点数预估：
  ```powershell
  D:\Flow\.venv\Scripts\flow-studio.exe plan templates\wuwa_aemeath_demo\episodes\day03_demo.yaml
  ```

### 3. 一键自动化出片（支持断点续跑 / 单镜精修）
在 **T3 Code 内置浏览器已登录 Google Flow** 时，直接运行即可自动接管；若需脱离 T3 独立批跑，先双击 `launch_chrome.bat` 登录一次即可。

```powershell
# 单镜试跑验证（推荐先跑 1 镜确认角色脸部与声线）：
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml --only s01

# 跑完整集全流程（Nano Banana 2.1 关键帧 -> Omni 1.2 Flash 视频 -> FFmpeg 电影合成）：
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml

# 分阶段运行（先全部出图 0 点数挑满意的，再统一出视频，最后合成）：
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml --stage keyframes
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml --stage videos
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml --stage compose

# 某几个镜头不满意，单独重跑后重新合成：
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml --stage videos --only s05,s09 --force
D:\Flow\.venv\Scripts\flow-studio.exe run templates\wuwa_aemeath_demo\episodes\day03_demo.yaml --stage compose
```

## 2026 Google Flow 省点数 & 高一致性最佳实践
1. **强制 `x1` 单出省一半点数**：Flow 网页默认 `x2`（单次 48 点数），本工具自动切为 `x1`（720p 仅 24 点数；360p 粗剪更低），Nano Banana 2.1 生关键帧在 ULTRA 下为 **0 点数**。
2. **先出全集关键帧（0 点数）再出视频**：强烈建议先跑 `--stage keyframes`，在 `D:\Flow\output\<ep>\keyframes\` 人工扫一眼每镜构图和角色脸，满意后再跑 `--stage videos`，几乎零废片！
3. **原生对白 + 防 BGM 断层**：Prompt 编译器会自动附加 `strictly no background music, no soundtrack`，让 Omni 1.2 Flash 专注输出干净中文对白与环境音效，后期再把 `assets/bgm.mp3` 连续铺底并自动开启人声闪避（`bgm_ducking: true`）。
4. **首尾帧 & 尾帧无缝衔接**：相邻连续动作镜头设置 `chain_from_prev_last_frame: true`，自动用 FFmpeg 抽上一镜尾帧作为下一镜首帧。
