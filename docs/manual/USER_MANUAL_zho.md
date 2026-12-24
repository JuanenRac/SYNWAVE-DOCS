<!-- =============================================================================
SYNWAVE - user and installation manual
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | [Italiano](USER_MANUAL_ita.md) | [日本語](USER_MANUAL_jpn.md) | **简体中文** | [Português](USER_MANUAL_por.md)

# SYNWAVE 用户与安装手册

**SYNWAVE 的任何部分都尚未在硬件上验证。** 服务器运行在模拟子系统上，没有任何东西在发射，本手册中的任何操作都不会开始发射。本手册描述各仓库的主分支；部分功能比最近发布的版本更新。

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
| service | 是 | 否 | 否 | 是 | 是 | 否 | 是 |
| administrator | 是 | 否 | 否 | 是 | 是 | 否 | 是 |

密码至少 10 个字符。每位用户可在安全区域启用两步验证（身份验证器应用的验证码），并得到十个一次性恢复码，只显示一次。请与装有验证器的手机分开保存。管理员可以重置其他用户的两步验证。

## 6. 使用 Studio

- **页眉：** 连接、发射机状态、射频状况、用户、严重告警和 **请求射频静音**。
- **仪表板：** 发射机状态、时间基准、健康状况、活动告警、遥测。
- **配置档：** 配置事务（创建、暂存、验证、准备、提交）。只改参数，绝不解除安全锁定（不武装）。配置档功能本身尚未实现。
- **节目单：** 当前生效内容、每周节目表和一次性事件、手动覆盖。绝不开始发射。
- **RDS：** PI、PS、广播文本、交通公告，以及给编码器的设置文本。目前不向任何编码器发送。
- **告警：** 确认告警、清除锁存故障、查看事件。已关闭的告警会显示关闭时间，之后仍可确认。新的错误和严重告警的浏览器通知为可选，仅在页面打开时有效。
- **维护**（管理员）：服务器信息、日志、诊断、备份、启用时的重启、程序更新。
- 其他区域仍为空。主题和语言在页眉中选择。

**请求射频静音** 只做静音。只有收到确认后射频才显示为已静音；其他任何结果都表示射频可能未静音。停止到达的读数显示为过期或未知，绝不显示为正常。

"在此浏览器中记住我"会保持登录直到退出；不要在共用电脑上使用。

## 7. Android 应用

尚未发布任何应用安装包。请编译测试版，并在开启 USB 调试后安装：

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. 打开应用，输入带端口的服务器地址，例如 `<host>:8471`。有两个字段：设备网络（以太网）和屏幕的 Wi-Fi。
2. 若使用自签名证书，输入其 SHA-256 指纹。
3. 用用户名和密码（及一次性验证码）登录，或输入只能读取的令牌。

页面：**状态**（含请求射频静音）、**节目**、**告警**、**设置** 和 **系统**（有权限的角色可更新和备份）。每个命令都要确认，且不会保存起来稍后发送。"记住我"默认关闭。未加密的 `http://` 只接受私有网络地址。应用可选择在打开期间通知新的错误和严重告警。

## 8. 手表应用

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

手表可用用户名和密码或令牌登录，也可接收手机的会话：在手机应用中选择 **将此会话发送到手表**。手机需已保存证书指纹，且两个应用须用同一密钥签名（在同一台电脑上编译即满足）。登录前会显示证书指纹，请与服务器的核对。

它显示发射机状态、静音请求和活动告警，角色允许时可确认告警。不能操作射频、配置或故障。应用关闭时的提醒为可选，大约每 15 分钟检查一次。**它不是安全警报。**

## 9. 墙面屏幕

该固件 **尚未在任何屏幕上试过**。它为 Guition JC1060P470C (ESP32-P4) 编译。下载 SYNWAVE-HMI 工作流 "Firmware images" 的文件并写入完整镜像（会清除屏幕内容）：

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

在屏幕的设置中选择语言，在网络页面选择数据来源：USB 链路（默认，仅状态和静音），或经网络连接服务器（地址和某个 `operator` 的令牌）。HTTPS 只接受公共证书机构的证书，不接受服务器的自签名证书。安装时请在更新页面设置技术员代码。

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

应用不会自行更新：编译新版本并覆盖安装。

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
