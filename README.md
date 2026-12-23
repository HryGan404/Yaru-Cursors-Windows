# Yaru-Cursors-Windows

非官方 Windows 光标包，直接使用 [Ubuntu Yaru](https://github.com/ubuntu/yaru/tree/master/icons/Yaru/cursors) 的 13 个 CUR 和 2 个 ANI。位置选择和人员选择使用 Windows Aero。具体上游版本见压缩包内的 SOURCE.txt。

## Windows 10 / 11

1. 从本仓库 Releases 下载 Yaru-Cursors-Windows.zip，完整解压并保留目录。可用 PowerShell 的 `Get-FileHash .\Yaru-Cursors-Windows.zip` 与同版本 .sha256 文件核对。
2. 在解压后包含 install.ps1 的目录打开 PowerShell，运行 `.\install.ps1`。如果系统限制下载的脚本，请先审阅脚本并遵守本机执行策略。也可通过鼠标属性逐项浏览光标，顺序见 scheme.txt。
3. 在鼠标属性的“指针”页选择 **Yaru (Windows)**，点击“应用”。也可以按 Win+R 运行 `main.cpl` 打开。建议检查文本选择、链接点击、忙碌动画和多屏缩放。

安装只写入当前用户的 %LOCALAPPDATA%\Yaru-Cursors-Windows 和 HKCU\Control Panel\Cursors\Schemes 下的同名方案。再次安装会覆盖同名方案和文件，更新后请重新应用。卸载前先应用 Windows 默认方案，再运行 `.\uninstall.ps1`。

### 可选的 INF 安装方式

完整解压后右键点击 `install.inf`，选择“安装”（Windows 11 可能需先选择“显示更多选项”）。需要管理员权限。运行 main.cpl，在“指针”页选择 **Yaru (INF)** 并应用。此方式将光标复制到 %SystemRoot%\Cursors\Yaru-Cursors-Windows，并为执行安装的账户注册方案。

卸载时先切换到其他方案，再右键点击 uninstall.inf 选择“安装”。这会删除该方案和共享目录中的对应光标文件。请与 PowerShell 方式二选一，避免影响使用同一目录的其他账户。

## 构建与发布

使用 Python 3.10+，无需第三方库。运行 `python3 build.py` 生成 dist 下的 ZIP 和 SHA-256 校验文件。传入 `--sha <40位上游提交号>` 可固定版本。请从可信的项目源码构建。

将项目推送到独立 GitHub 仓库的默认分支并启用 Actions，允许工作流写入仓库内容。首次在 Actions → Release → Run workflow 手动运行，之后每月 1 日 UTC 03:17（北京时间 11:17） 检查 master。公开仓库长期无活动时定时任务可能被 GitHub 停用。

工作流比较最新正式 Release 说明中的内容指纹。光标、许可、脚本或说明变更才发布，来源提交号单独变化不会触发发布。请保留自动生成的指纹。每次发布保留历史版本。上游文件改名或格式校验失败时停止发布，检查 Actions 日志并更新 build.py 的 FILES。Windows 测试覆盖安装和卸载，视觉效果仍需人工确认。

发布标签使用 UTC 日期（例如 v2026.12.23），同日再次发布依次追加 .1、.2。附件名固定，可直接下载[最新版 ZIP](https://github.com/HryGan404/Yaru-Cursors-Windows/releases/latest/download/Yaru-Cursors-Windows.zip)。

## 授权

光标原样来自 [Yaru Icons](https://snwh.org/)，遵循上游双许可 GPL-3.0 或 CC BY-SA 4.0，详见随包提供的 COPYING、LICENSE_GPL3 和 LICENSE_CCBYSA。本项目与 Ubuntu 官方无隶属关系。
