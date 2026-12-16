# 酷儿理论群像

朱迪斯·巴特勒与酷儿理论作者的叙事导读：十六章按时间推进的正文，外加人物（40 位）、著作（70 部）、对话（14 场论争）、概念（44 个）、年表五个交叉入口。内容依据作者们的著作、访谈和学术史研究写成，引文均为简短转述；未逐条联网核对。

纯静态页面：`index.html` 包含全部内容和脚本。

## 在 iPhone 上使用

用 Safari 打开网址 → 分享 → 添加到主屏幕。打开过一次后可以离线阅读（`sw.js` 缓存页面和用到的字体分块）。阅读位置和设置只保存在本机。

## 修改

`index.html` 由另一处的源文件生成（`reading/queer-theory/src/`，运行 `python3 build.py`），不要直接手改。改完后把 `sw.js` 里的 `CACHE` 版本号加一，再推送到 main，GitHub Actions 会自动发布。图标由 `tools/icons.py` 生成。

## 素材与许可

- 字体：[霞鹜文楷 GB 屏幕阅读版](https://github.com/lxgw/LxgwWenKai-Screen)（SIL OFL 1.1），网页分包来自 [lxgw-wenkai-screen-web](https://github.com/CMBill/lxgw-wenkai-screen-web)。许可证见 `licenses/`。
