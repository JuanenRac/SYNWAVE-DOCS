<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | [Italiano](USER_MANUAL_ita.md) | [日本語](USER_MANUAL_jpn.md) | **简体中文** | [Português](USER_MANUAL_por.md)

# SYNWAVE 用户与安装手册

**SYNWAVE 的任何内容都尚未在硬件上验证。** 服务器运行在模拟子系统上，不会发射任何信号，本文描述的任何操作也不会启动发射。本手册描述最新的发布版本。要一步步用网络电台组成复用，请看：[创建你的复用](CREATE_MULTIPLEX_zho.md)。

## 1. 组成部分

| 部分 | 仓库 | 用途 |
|---|---|---|
| 服务器 | SYNWAVE-SERVER | 状态、用户、告警、节目单、RDS、更新；HTTP、WebSocket 和 MQTT |
| Studio | SYNWAVE-STUDIO | 在网页浏览器中操作和配置 |
| Android 应用 | SYNWAVE-ANDROID | 用手机或平板监视和控制 |
| 手表应用 | SYNWAVE-WATCH-ANDROID | 在 Wear OS 手表上查看状态、告警和提醒 |
| 墙面屏幕 | SYNWAVE-HMI | ESP32-P4 触摸屏本地面板固件 |
| 安装程序 | SYNWAVE-OS | 在计算模块上安装服务器和 Studio |
| 运维 | SYNWAVE-INFRA | 软件包签名、健康检查、备份 |
| 源码更新工具 | SYNWAVE-UPDATER | 在工作电脑上获取和更新仓库 |

## 2. 准备条件

- 在一台电脑上试用：Git 和 Node.js 22.13 或更高版本。
- 安装：装有 Debian trixie (arm64) 的 Raspberry Pi CM5，安装期间可访问网络，Python 3 和 OpenSSL。
- Android 应用：Android 8.0 或更高版本。手表应用：Wear OS 3 (Android 11) 或更高版本。编译需要 Android SDK 和 JDK。
- 源码更新工具：Python 3.10 或更高版本。

## 3. 在一台电脑上试用

生成一个令牌及其摘要。只保存摘要，请自行保管令牌。

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

在仓库之外写一个包含该摘要的安全文件：

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

启动服务器（监听 `http://127.0.0.1:8470`）：

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

在另一个终端启动 Studio 并打开 `http://127.0.0.1:5179`：

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. 安装到计算模块

安装程序只在容器中演练过，**未在真实设备上运行**。安装永远不会开启射频。

一条命令即可安装最新发布版本（含 DAB+ 电台服务）：

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

手动安装：

**第 1 步。** 在设备上用你的用户执行：

```bash
sudo apt install python3 openssl
git clone https://github.com/JuanenRac/SYNWAVE-OS.git
git clone https://github.com/JuanenRac/SYNWAVE-INFRA.git
base=https://nodejs.org/dist/latest-v22.x
curl -fsSLO "$base/SHASUMS256.txt"
file="$(grep -o 'node-v22\.[0-9.]*-linux-arm64\.tar\.xz' SHASUMS256.txt)"
curl -fsSLO "$base/$file"
grep " $file\$" SHASUMS256.txt | sha256sum -c -
```

**第 2 步。** 把服务器和 Studio 发布版的六个文件放入文件夹 `~/packages`：`synwave-server-X.Y.Z.tgz` 和 `synwave-studio-X.Y.Z.tgz`，各带 `.sha256` 和 `.sig`。安装程序拒绝未签名的软件包。已发布版本的签名公钥是 `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0`；[如何校验下载](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md)。如需给自己的软件包签名，请使用自己的密钥和 SYNWAVE-SERVER 的 `tools/sign_package.mjs`。

**第 3 步。** 先校验，再查看计划（第二条命令，不做任何改动），然后安装。`<host>` 是浏览器使用的名称或地址。若 Studio 只应在本机访问，去掉 `--https-bind 0.0.0.0`。

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

程序位于 `/opt/synwave`，设置位于 `/etc/synwave`，数据位于 `/var/lib/synwave/data`。服务器仅在 `127.0.0.1:8470`；Studio 通过 HTTPS 在端口 `8471` 提供，使用自签名证书，浏览器在你信任之前会警告（也可用 `--tls-cert` 和 `--tls-key` 提供自己的证书）。防火墙不会被修改：如有防火墙，请自行开放端口 8471。

**第 4 步。** 打开 `https://<host>:8471`，用第一位管理员的令牌登录，创建用户，然后删除令牌文件：

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

手机和手表可以用以下指纹核对证书：

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. 用户与登录

没有内置的用户或密码。管理员在 Studio 的 **安全** 区域创建用户（服务器需要数据文件夹，安装程序会设置好）。

| 角色 | 读取 | 确认告警 | 配置 | 请求射频静音 | 清除故障 | 修改节目单 | 更新 |
|---|---|---|---|---|---|---|---|
| viewer | 是 | 否 | 否 | 否 | 否 | 否 | 否 |
| operator | 是 | 是 | 否 | 是 | 否 | 是 | 否 |
| engineer | 是 | 是 | 是 | 是 | 否 | 是 | 否 |
| service | 是 | 是 | 否 | 是 | 是 | 否 | 是 |
| administrator | 是 | 是 | 否 | 是 | 是 | 否 | 是 |
| auditor | 否 | 否 | 否 | 否 | 否 | 否 | 否 |

`auditor` 角色只能读取审计记录。 密码至少 10 个字符。每位用户可在安全区域启用两步验证（身份验证器应用的验证码），并得到十个一次性恢复码，只显示一次。请与装有验证器的手机分开保存。管理员可以重置其他用户的两步验证。

## 6. 使用 Studio

- **页眉：** 连接、发射机状态、射频状况、用户、严重告警和 **请求射频静音**。
- **仪表板:** 发射机状态、时间基准、健康状况、活动告警、遥测。
- **全部输出:** 同时最多 8 个 FM 电台和 4 个 DAB 复用，每个在确认后开启或关闭。全部为模拟。
- **播出:** 网络电台的复用（[指南](CREATE_MULTIPLEX_zho.md)），以及用于模拟 DAB 链路的复用文件。
- **FM**、**DAB**、**功率放大器** 和电源: 读数（模拟时有标记），以及按时段设定的输出电平（模拟输出）。
- **射频:** 布防与开播，仅发送给模拟监控器，且仅在服务器开启时。**分析仪:** 射频分析仪接收到的内容，电平为相对值。
- **节目**、**RDS**、**设置**、节点、**告警**、维护、**安全** 和 **帮助**。目前尚未向 RDS 编码器发送任何内容。
- 配置档案尚未实现；验证、同步和网络页面仍为空。主题和语言在页眉中选择。

**请求射频静音** 只做静音。只有收到确认后射频才显示为已静音；其他任何结果都表示射频可能未静音。停止到达的读数显示为过期或未知，绝不显示为正常。

"在此浏览器中记住我"会保持登录直到退出；不要在共用电脑上使用。

## 7. Android 应用

从 SYNWAVE-ANDROID 的发布版本下载 `SYNWAVE-ANDROID-<version>.apk` 及其 `.sha256` 并安装；或自行编译测试版，开启 USB 调试后安装：

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. 打开应用，输入带端口的服务器地址，例如 `<host>:8471`。有两个字段：设备网络（以太网）和屏幕的 Wi-Fi。
2. 若使用自签名证书，输入其 SHA-256 指纹。
3. 用用户名和密码（及一次性验证码）登录，或输入只能读取的令牌。

页面：**状态**（含请求射频静音）、**节目**、**告警**、**设置** 和 **系统**（有权限的角色可更新和备份）。每个命令都要确认，且不会保存起来稍后发送。"记住我"默认关闭。未加密的 `http://` 只接受私有网络地址。应用可选择在打开期间通知新的错误和严重告警。它还有 **全部输出**（8 个 FM 和 4 个 DAB）、频谱、DAB+ 电台页面、历史记录以及布防和开播页面（模拟）。

## 8. 手表应用

从其发布版本下载 `SYNWAVE-WATCH-ANDROID-<version>.apk`，或自行编译：

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

手表可用用户名和密码或令牌登录，也可接收手机的会话：在手机应用中选择 **将此会话发送到手表**。手机需已保存证书指纹，且两个应用须用同一密钥签名（发布版即如此）。登录前会显示证书指纹，请与服务器的核对。

它显示发射机状态、静音请求和活动告警，在角色允许时可确认告警，并有一个需要确认的 **停止** 按钮。它不能布防或开播，也不能改动配置或故障。应用关闭时的通知为可选项，大约每 15 分钟检查一次。**它不是安全警报。**

## 9. 墙面屏幕

在硬件上只试过一点：通过 USB 写入屏幕的固件能够显示，屏幕有响应。其页面、触摸、网络、USB 连接和更新 **尚未在屏幕上验证**。它为 Guition JC1060P470C (ESP32-P4) 编译。从 SYNWAVE-HMI 的发布版本下载 `synwave-hmi-<version>-esp32p4-complete.bin` 并写入（这会擦除屏幕）：

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

在屏幕的 **设置** 中选择语言，在 **网络** 中选择数据来源：USB 连接（默认，仅状态和静音）或网络服务器，填写其地址、`operator` 的令牌（要修改技术设置和复用需 `engineer`），并按指纹配对其证书。安装时在 **更新** 页面设置技术员代码。计算机端的 USB 连接由 SYNWAVE-HMI 的 `synwave-hmi-link` 或 SYNWAVE-SERVER 的 `hmi-bridge` 提供（后者出厂关闭，见该仓库的 `docs/HMI_USB.md`）；两者只运行其一，切勿同时运行。

## 10. 更新

每个软件包都必须带有效签名。所有自动方式在你开启之前都是关闭的，没有人下达命令就不会安装任何内容。

### 通过 Studio 或 Android 应用

在设备上开启一次更新功能：

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

然后以 `service` 或 `administrator` 身份进入 **维护**：从 GitHub 获取最新版，或上传软件包及其签名；核对显示内容后安装（Studio 中也可定时安装）。每次安装需确认两次，要求发射机静音已确认且未武装，安装后保持静音。若新版本不响应，会恢复上一版本。你也可以手动恢复上一版本。

### 通过命令行

把更新的已签名软件包放入 `~/packages`，再次执行第 4 节的安装命令（只有更换 Node.js 时才需要 `--node-archive`）。回退：

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### 墙面屏幕

在更新页面：从 GitHub 获取，或选择 "Receive a package" 并用 SYNWAVE-HMI 的 `tools/send_package.py` 发送。需要技术员代码。无法稳定运行的镜像会在下次重启时回退。

### Android 与手表

应用不会自动更新：下载新的 APK 覆盖安装。

### 工作电脑上的源码

SYNWAVE-UPDATER 每次克隆、编译和更新一个仓库。未经你选择，不会更新任何仓库。

```bash
git clone https://github.com/JuanenRac/SYNWAVE-UPDATER.git
cd SYNWAVE-UPDATER
python3 -m venv .venv
.venv/bin/pip install -e ".[gui]"     # Windows: .venv\Scripts\pip
./run.sh                              # Windows: run.bat
./run.sh --cli status
./run.sh --cli install SYNWAVE-SERVER
./run.sh --cli update SYNWAVE-SERVER
```

## 11. 备份、健康检查与卸载

整机备份 **未加密** 且包含密钥：请像保护设备一样妥善保管。

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

恢复：

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

服务器还在 **维护** 中提供自己的加密备份（口令至少 12 个字符）。恢复它要求发射机静音且未武装，并会结束所有会话。

健康检查（不做任何改动）：

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

卸载程序；除非加 `--purge`，设置和数据会保留：

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. 安全

- 软件显示的静音或未武装状态不是安全装置。独立的硬件禁止电路拥有最终决定权。
- 缺失或过时的数值表示未知。
- 不要凭借本软件连接天线、功放或任何射频负载：这一切都未在硬件上验证。
- 运行发射机需要你所在国家的许可。

## 13. 出现问题时

| 现象 | 检查内容 |
|---|---|
| 无法登录 | 令牌摘要或用户；一分钟内失败 10 次后请等一分钟 |
| Studio 收不到实时事件 | `SYNWAVE_ALLOWED_ORIGINS` 须包含 Studio 的地址 |
| 服务器无法启动 | 某项设置的值无法识别；查看 `sudo journalctl -u synwave-server` |
| 安装程序拒绝软件包 | 缺少 `.sha256` 或 `.sig`，或公钥不同 |
| 应用无法连接 | 端口 8471、带端口的地址、正确的证书指纹 |
| 更新被拒绝 | 查看原因：更新未开启、无公钥、签名错误或发射机未静音且未解除武装 |
