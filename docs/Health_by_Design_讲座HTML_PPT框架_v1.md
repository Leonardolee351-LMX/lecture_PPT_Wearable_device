# HEALTH BY DESIGN 讲座 HTML-PPT 框架方案 v1

> 基于五张前置参考框架图的结构、讲者原始大纲 PDF、交接文档与 V1.1（53 页）基线整理。
> 本框架是「改版蓝图」，与《课堂讲述内容总纲 v1》配套：总纲回答"讲什么"，本框架回答"怎么排、用什么组件、配什么素材"。

---

## 一、总体结构（建议 53–56 页，16:9 / 1600×900 画布）

| 段落 | 页码 | 页数 | 教学功能 | 页面类型 |
|---|---|---|---|---|
| PROLOGUE 开场 | P01–P03 | 3 | 建立语境、讲者背书、给出地图 | 封面 / 介绍 / 中文目录 |
| LEVEL 01 DISCOVER | P04–P20 | 17 | 建立 Design Taste & Product Sense | 章节页 / 行业铺垫 / 价值地图 / 案例×4 / 艺术参考 / 方法论×2 |
| LEVEL 02 BUILD | P21–P34 | 14 | 建立 Technical Literacy | 章节页 / 技术铺垫 / 案例×2 / 练习×2 / 词典 / 方法论×3 / 拓展 / 休息 |
| LEVEL 03 ENGAGE | P35–P48 | 14 | 建立 Experience Design Thinking | 章节页 / 轻松开场 / 练习×2 / 机制归纳 / 概念 / 案例×2 / 方法论×3 / 拓展 |
| LEVEL 999 CREATE | P49–P53 | 5 | 转化为开题与原型 | 章节页 / 复盘 / 开题画布 / 资源 / 结尾 |

**弹性规则**：ChewBit 可按论文拆为 3 页（+1）；第一章方法论后可加 1 页精简素材库（+1）。页数不必机械维持 53，但不能为压缩页数牺牲案例图可读性。

---

## 二、叙事主线（一张图看懂全课）

```
封面 → 自我介绍 → 中文目录
   ↓
L1 从场景发现机会：行业铺垫 → 四种价值 → 4 个核心案例 → 艺术的身体表达(GER) → 七维方法 → Observe-Transfer
   ↓
L2 拆开体验看机器：技术铺垫 → Vision Pro(输入) / Oura(输出) → 头手身练习 → 传感器词典 → 硬件链路 → 数据含义 → 人机数据闭环 → 师门拓展 → 休息
   ↓
L3 让机制可迁移：游戏Logo轻松开场 → 拆游戏练习 → 机制归类 → Game≠Gamification → Pokémon Sleep / Nintendo Switch Sports → 机制到方案 → 八角 → 边界 → 机制素材库
   ↓
L999 变成自己的项目：复盘 → 开题画布 → 资源库 → 个人网站/社交/Q&A
```

**统一节奏**：每章 Background → Case Study → Hands-on → Methodology → Extension；
第三章特殊顺序：轻松开场 → 练习 → 初步归纳 → 应用案例 → 最终方法论 → 拓展。

---

## 三、页面类型与组件系统（统一复用，避免"全篇同一组卡片"）

| 组件 | 使用页面 | 设计要点 |
|---|---|---|
| **封面组件** | P01、P04、P21、P35、P49 | 大标题 + 章节编号 + 一句主张（Slogan），对应参考图的章节过渡页 |
| **中文目录组件** | P03 | 中文原标题 + 英文副标；999 用强调色块 |
| **行业/价值铺垫组件** | P05、P06、P22 | 四象限/四卡片，每张配真实缩略图 + 一句定义 |
| **案例 Hero 组件** | P07/P10/P13/P16、P23/P25、P41/P43 | 真实官方图占主视觉，标题 + 价值标签 + 来源行 |
| **七维品鉴组件** | P07–P09、P10–P12、P13–P15 | 官方图上叠加引线/局部放大/编号，支撑每个设计判断 |
| **机制/链路图组件** | P17、P24、P26、P30、P32、P39、P42、P44、P45、P48 | 自绘流程/闭环，统一标注"教学示意" |
| **课堂练习组件** | P27、P28、P37、P38 | 计时器（开始/重置）+ 三栏白板（复制/清空）+ 便利贴视觉 |
| **知识库入口组件** | P29 | 两个本地 HTML 入口按钮（可穿戴 HCI 字典=主入口、MediaPipe 图解=摄像头可视化补充）+ 课堂索引预览，标注"非词典本体" |
| **方法论组件** | P19、P20、P31、P46、P47 | 编号步骤 + Takeaway 强调条 |
| **拓展素材组件** | P18、P33、P48 | 真实海报/论文图 + 边界提示 |
| **结尾组件** | P52、P53 | 资源分类 + 个人网站/社交/二维码 + Q&A |

---

## 四、案例页标准模板（前三个工业案例：严格七维三页）

```
┌─ 第 1 页：问题定义 ────────────────┐
│ 价值标签 / 工业界 / 案例名 + 主张       │
│ 01 用户  ｜ 02 场景  ｜ 03 核心痛点      │
│ [官方真实情境图，标注型号/版本/来源]     │
└──────────────────────────────────┘
┌─ 第 2 页：Solution 与设计品鉴 ───────┐
│ 04 Solution（流程一句话）              │
│ FORM & ERGONOMICS：造型/人因为什么这样  │
│ INTERACTION & PRODUCT SENSE：界面/节奏  │
│ [官方图 + 引线/局部放大/编号]           │
└──────────────────────────────────┘
┌─ 第 3 页：机制、验证与洞察 ──────────┐
│ 05 传感器与行为 ｜ 06 结果与验证（证据等级）│
│ 07 Design Insight + 学生迁移方向        │
│ [技术/证据/示意分层，事实与推论分色]     │
└──────────────────────────────────┘
```

- **ChewBit 例外**：2 页（研究问题+贡献 / 体验解构与气动重构），必须基于原论文术语与图号。
- **品鉴纪律**：每个设计判断都要有"具体观察依据"（图上引线/放大/编号/真实界面流程），不写"高级、简约、有趣"等空泛形容词。
- **证据分层**：监管许可 / 技术验证 / 用户体验研究 / 临床效果分色标注，推论用不同视觉权重。

---

## 五、视觉设计系统（运动 × 品牌美学 × 极简）

| Token | 值 | 用途 |
|---|---|---|
| Track Black | `#19211B` | 主背景 / 正文深色 |
| Volt Green | `#D8FA57` | 强调、编号、Takeaway、进度 |
| Warm White | `#F3F4ED` | 浅色页面底 / 反白文字 |
| Muted Grey | `#5C665B` | 辅助信息、来源标注 |

- **基调**：运动品牌广告的图文节奏、强排版、大留白、强对比、真实摄影；不是科技蓝、不是密集教学卡片、不是霓虹装饰。
- **字体**：中文正文投影可读（建议思源黑体/苹方等本地安全回退）；英文作辅助标签，不取代中文目录与章节原标题。
- **节奏**：真实产品视觉优先，章节页/案例页/方法论页/练习页使用不同版式，避免全篇同构。
- **图片规范**：保持比例与清晰度，不粗暴裁掉传感器/UI/论文注释；机制图可自绘但标"教学示意"；本地或 base64 内嵌，断网可见。

---

## 六、素材资产清单与获取计划（官方案例原图）

> 讲者明确要求：务必到官网下载官方素材资产放进 PPT 介绍案例。**官方原图已全部下载并校验**，完整清单见 `assets/素材清单.md`；案例原图按 `assets/cases/<案例>/` 分目录存放，师门海报见 `assets/posters/`。真实图无法取得的已明确列缺口，**不得用生成图/图库图顶替**。

| # | 案例 | 必需素材 | 官方来源 URL | 状态 |
|---|---|---|---|---|
| 1 | Lingo | 上臂贴片使用情境、产品特写、App 曲线/事件界面 | https://www.hellolingo.com/ ；FDA K233655 | 已下载 10 项 → `cases/lingo/` |
| 2 | Muse 2 | 头带造型、冥想场景、声景/App 界面 | https://choosemuse.com/products/muse-2 | 已下载 12 项 → `cases/muse2/` |
| 3 | Sword Move | 使用场景、腕表+周计划界面、服务流程 | https://sword.com/solutions/move （官方 CDN 原图） | 已下载 8 项 → `cases/sword_move/` |
| 4 | ChewBit | 论文装置图、硬度/内聚性/黏性反馈机制图（按图号） | https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf ；DOI 10.1145/3757373.3763764 | 已下载核对：14 张论文原图 + PDF + 预览 → `cases/chewbit/`、`papers/` |
| 5 | GER Mood Sweater | 作品原图（含摄影） | https://www.sensoree.com/artifacts/ger-mood-sweater/ | 已下载 6 项 → `cases/ger_mood_sweater/` |
| 6 | Vision Pro | 官方产品图/技术规格 | https://www.apple.com/apple-vision-pro/ ；/specs/ | 已下载 7 项 → `cases/visionpro/` |
| 7 | Oura Ring 4 | 官方产品图、传感器位置说明 | https://ouraring.com/oovalife （imgix 签名原图） | 已下载 8 项 → `cases/oura_ring4/` |
| 8 | 师门海报×2 | **只用 ChewBit 与 Weighted Walking（膝盖/下肢）**，已移除 LiqMetCraft | V1.1 内嵌海报已提取；Weighted Walking 官方项目图 | 已核验 → `posters/`、`papers/` |
| 9 | 游戏 Logo | 原神/Minecraft/王者荣耀/星露谷/Hades/动森（少量） | 各游戏官网 | 未下载（非案例原图，第三章练习用；需要时再补） |
| 10 | Pokémon Sleep | 真实 UI、关键发现流程 | https://www.pokemonsleep.net/en/ | 已下载 7 项 → `cases/pokemon_sleep/` |
| 11 | Nintendo Switch Sports | 任天堂官方产品图/截图、Joy-Con 与腿部固定带使用图 | https://nintendoswitchsports.nintendo.com/ ; https://www.nintendo.com/us/store/products/nintendo-switch-sports-switch/ | 已下载 12 项 → `cases/switch_sports/`（Finch/Ring Fit 已移除） |
| 13 | Octalysis | 八角图（标注来源） | https://yukaichou.com/gamification-examples/octalysis-complete-gamification-framework/ | 已下载 → `cases/octalysis/` |
| 14 | 个人主页素材 | Portfolio 2026 截图、二维码 | https://leonardolee351-lmx.github.io/Leonardo_Portfolio_2026/index.html | URL 已确认；二维码已保存，主页截图未抓取 |
| 15 | 微信二维码 | `assets/qr/wechat.jpg` | 讲者提供（Leonardo Li，中国香港九龙城区） | 已保存 |
| 16 | 小红书二维码 | `assets/qr/xiaohongshu.jpg` | 讲者提供（小红书号 310709340） | 已保存 |
| 17 | 词典①可穿戴HCI | `assets/可穿戴HCI硬件字典.html` | 讲者提供，主词典（17传感器/10执行器/12位点） | 已保存 |
| 18 | 词典②MediaPipe图解 | `assets/mediapipe/mediapipe-guide/index.html` | 讲者提供，摄像头检测+TouchDesigner | 已保存 |
| 19 | 论文 ChewBit | `assets/papers/ChewBit-2025.pdf` + 预览图 | https://neoluxqq.github.io/assets/pdf/ChewBit-20251215.pdf | 已下载 |
| 20 | 论文 Weighted Walking/PropelWalker | 项目图 `assets/papers/PropelWalker-project.jpg` + V1.1 海报 | DOI 10.1145/3476122.3484842；IEEE TVCG 付费，无开放 PDF | 图已下载，PDF受限 |

> 逐文件尺寸、原始 URL、缺口说明见 `assets/素材清单.md`（94 项有效素材）。下一步 PDF 制作直接引用 `assets/cases/` 与 `assets/posters/` 中的本地文件即可。

---

## 七、交互功能清单（沿用 V1.1，逐项现场回归测试）

- 翻页：← → 方向键；目录导航（G）；页码/进度
- 全屏：F；备注：N；打印/PDF
- 计时器：L2 练习 10:00、L3 练习 08:00、休息 10:00（开始/重置）
- 白板：L2 三组、L3 三栏，输入/复制/清空，localStorage 保存
- 游戏提示显隐：P36"显示/隐藏机制提示"（练习前不公布答案）
- 词典入口：P29 两个本地 HTML 按钮打开（可穿戴 HCI 字典 + MediaPipe 图解），断网可用
- 外部链接与二维码：微信/小红书二维码用 `assets/qr/` 本地图，交付前逐个扫码核验
- 现场验证：file:// 断网、1920×1080 与 1280×720、字体、剪贴板、扫码、打印分页、控制台无报错

---

## 八、改版执行顺序（对齐交接文档优先级）

- **P0** 官方素材真实下载 + 离线内嵌；第一章具体品鉴与证据分层；七维分析完整覆盖
- **P1** 第二、三章真实视觉与教学顺序；游戏 Logo 替换文字；词典集成（待源文件）
- **P2** 全局设计系统精修；交互与现场回归测试；结尾扫码验证

---

## 九、交付物约定

1. `Health_by_Design_Lecture_v1_2.html`（保留 V1.1 不覆盖）
2. `assets/` 本地素材目录（或 base64 内嵌）
3. `素材清单.md`（页面 / 项目 / 原始 URL / 文件 / 版本 / 许可来源）
4. `变更说明与测试结果.md`（完成 / 受阻 / 待讲者确认）
5. 配套文档：《课堂讲述内容总纲 v1》《讲座 HTML-PPT 框架 v1》
