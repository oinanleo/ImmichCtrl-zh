# ImmichCtrl-zh

[ImmichCtrl](https://github.com/VoidedKN0X/ImmichCtrl)（自托管照片服务器 Immich 的安卓客户端）的**中文版**。

- 只做一件事：把界面文案换成中文。功能、包名、权限与官方版完全一致。
- 每天自动检查上游：官方发新版就自动出新一版中文 APK；译文有更新也会自动重出（`-zh.N`）。
- 译文完整覆盖官方全部 982 条字符串（含复数），跟随系统语言自动生效（Android 的「应用语言」设置里也可单独选中文）。

## 安装

1. 打开 [Releases](../../releases/latest)，下载 `ImmichCtrl-zh.apk`。
2. **首次安装需先卸载官方版**（签名密钥不同，安卓不允许直接覆盖）。
3. 之后可用 [Obtainium](https://github.com/ImranR98/Obtainium) 添加本仓库地址，自动收更新。

## 原理

上游把文案全部收在 `values*/strings.xml` 里（无界面硬编码），所以汉化只需添加 `values-zh/`，不碰任何逻辑代码。CI 工作流（`zh-build.yml`）从上游取最新 tag 源码 → 打中文补丁 → 编译 → 用本仓库自己的密钥签名 → 发 release。汉化文件有变化时会按指纹自动重出新版。

## 验证

- APK 的 SHA-256 在每个 release 的资产与说明里。
- 源码快照与补丁脚本（`zh/patch.py`）都在本仓库，可自行复现编译。
- 上游版本：GPL-3.0；本仓库同样以 GPL-3.0 发布。
