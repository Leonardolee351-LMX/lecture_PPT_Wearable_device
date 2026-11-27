# Gamify Design Strategy in Healthcare Intelligence System

**Health by Design · 可穿戴医疗设备与游戏化设计讲座课件**

在线阅览（GitHub Pages）：

> **https://leonardolee351-lmx.github.io/lecture_PPT_Wearable_device/**

打开即为完整课件，无需安装、无需联网加载外部资源（图片与字体均已本地化）。

---

## 仓库内容

| 路径 | 说明 |
|---|---|
| `index.html` | **在线课件入口**，与 `Health_by_Design_Lecture_v1_13.html` 内容完全一致 |
| `Health_by_Design_Lecture_v1_13.html` | 最新版单文件课件（54 页，原始文件名） |
| `assets/` | 课件引用的全部本地素材（官方产品图、App UI、二维码、图解、字体） |
| `assets/gamification_methods/` | 新建图集：游戏理论 / 游戏化服务设计方法论，含 `README.md` 与 `sources.json` 来源清单 |
| `sticky-board/` | 课堂共创便利贴网页（扫码进入，云端实时同步） |
| `build/` | 各版本可复现生成脚本 `build_v12.py` → `build_v113.py` |
| `docs/` | 课堂讲述内容总纲、HTML-PPT 框架、素材清单 |

## 课件操作

| 按键 | 功能 |
|---|---|
| `←` `→` / 空格 | 翻页 |
| `G` | 打开分层目录（大章节 / 小章节，可直接跳转） |
| `N` | 讲者备注 |
| `F` | 全屏 |
| 浏览器打印 | 导出 PDF（每页独立分页，背景图形已开启打印） |

互动页（sensor / game）内含放大二维码与「在课件内打开实时投屏」按钮，学生扫码后张贴的内容会显示在云端便利贴墙。

## 内容与素材边界

- 讲座内容以交接文档与 V1.1 HTML 为基线；PDF 为早期参考，不作为最新事实来源。
- 案例图片均来自品牌官网 / App Store 官方截图 / 论文原图，仅用于课堂教学引用，版权归原作者。
- Vision Pro 传感器分布图解为基于 Apple 官方产品图自制的**教学示意标注**，非 Apple 官方技术图纸。
- 八角行为分析框架来自 Yu-kai Chou / Octalysis；`assets/gamification_methods/` 内方法论图来自公开中文设计资料，非小红书站内图（小红书搜索有登录墙，未能取得站内图片，详见该目录 README）。
- 课件不把体验研究表述为临床疗效，不引用全黑或无法辨识的素材。

## 本地使用

直接双击 `index.html` 即可离线播放；若需要发给他人，请**连同 `assets/` 文件夹一起打包**（或下载本仓库 ZIP），单独发送 HTML 会导致图片缺失。

---

*最后更新：2026-11-27 · 版本 V1.13*
