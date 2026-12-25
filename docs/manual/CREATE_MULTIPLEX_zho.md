<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](CREATE_MULTIPLEX.md) | [Español](CREATE_MULTIPLEX_spa.md) | [Deutsch](CREATE_MULTIPLEX_deu.md) | [Français](CREATE_MULTIPLEX_fra.md) | [Italiano](CREATE_MULTIPLEX_ita.md) | [日本語](CREATE_MULTIPLEX_jpn.md) | **简体中文** | [Português](CREATE_MULTIPLEX_por.md)

# 创建你的复用

本指南一步步说明如何用 SYNWAVE-STUDIO（网页浏览器）或 SYNWAVE-HMI 屏幕，把网络电台组成一个 DAB+ 复用。

**这是处理真实音频的软件。没有无线电输出，不会发射任何信号。** 结果是一个 ETI 文件和一路 EDI 流。尚未用接收机、发射机或真实计算模块验证（安装过程在容器中演练过），屏幕也只在其模拟器中试过。

这是单独的一个复用，与服务器的四路 DAB 输出（**全部输出** 页面，均为模拟）无关。

## 1. 需要什么

| 部分 | 版本 | 作用 |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 或更新 | 用户以及来自 Studio 和屏幕的指令 |
| SYNWAVE-STUDIO | 0.0.7 或更新 | 浏览器中的编辑器 |
| SYNWAVE-MUX | 0.0.6 或更新 | 电台服务：接收网络流，编码并复用 |
| SYNWAVE-HMI（可选） | 0.0.6 或更新 | 触摸屏上的编辑器 |

- 一台装有 Debian trixie（arm64）并能上网的 Raspberry Pi CM5，以及 `git`、`python3` 和 `openssl`。
- 你有权使用的网络流地址（`http` 或 `https`）。

## 2. 安装

在设备上执行一条命令即可安装服务器、Studio 和电台服务的最新发布版本：

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

结束时显示 `CHECK=PASS` 或 `CHECK=FAIL`。然后读取首个管理员的令牌，打开 `https://<host>:8471`，用它登录，在 **安全** 中创建 **工程师** 角色的用户，并删除令牌文件：

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

证书是自签名的，在你信任之前浏览器会提示警告。`--lan` 把 Studio 开放给你的局域网；切勿开放到互联网。

电台服务启动时带有 **十个仅供实验室测试的示例电台**。其音频和台标归各电台所有：请勿转发，也不要发射。

## 3. 容量

一个复用有 864 个容量单元（CU），电台服务最多接受 16 个电台。DAB+ 且保护级别 3-A（出厂值）时：

| 比特率（kbit/s） | 每个电台的 CU | 该速率可容纳的电台数 |
|---|---|---|
| 48 | 36 | 16 |
| 64 | 48 | 16 |
| 80 | 60 | 14 |
| 96（出厂值） | 72 | 12 |
| 128 | 96 | 9 |

放不下的复用会被拒绝。

## 4. 使用 Studio

打开 **播出**，如果出现两个标签页，选择 **实时电台**。需要工程师或管理员角色。更改立即生效。

1. **从空白开始：** 点 **新建复用**，再点 **从空白开始** 并确认。想先保留示例，可输入名称后点 **另存为**。
2. **命名：** **编辑复用名称**：名称（最多 16 个字符，不带重音）、短名称（8 个）、标识 EId（4 位十六进制）和国家代码 ECC（2 位）。自带的 `E5F0` 和 `E2` 是西班牙的实验室标识；真实复用要用分配给你的值。
3. **测试网络流：** **添加前先测试数据流** 可在加入复用之前查看其电平。
4. **添加：** **+ 添加电台**。只需名称和流地址；接收机上的名称、短名称和业务标识会由名称生成。还可设置备用地址、备用文件、流无标题时显示的文字、节目类型、语言、DAB+ 或 DAB（MPEG Layer II）、声道模式、比特率、保护级别和台标。点 **保存**。逐个添加各电台。
5. **检查：** 每张卡片显示电平表、流标题、当前播出的来源和告警。**在此收听** 可在浏览器中播放。
6. **排序与调整：** 箭头改变顺序；**子通道** 显示每个业务占用多少。
7. **保存：** 打开 **已保存的复用**，输入名称并点 **另存为**。保存的复用是一份副本，只有再次保存时才会改变。
8. **输出：** **ETI 与 EDI 输出** 显示去向，并可增加 UDP 或 TCP 的 EDI 目的地（添加之前为关闭）。**停止输出** 和 **启动输出** 停止和启动复用器。

修改名称、顺序或比特率会重启复用器并使输出中断几秒；Studio 会先询问。编辑器的各项功能都可在 **功能** 中关闭。

局域网内的网络流在你允许之前会被拒绝：

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

## 5. 检查结果

复用器在 `/var/lib/synwave-stations/chain` 写入 `out.eti` 和 `out.edi`，并在 `127.0.0.1:9101` 提供实时 ETI、在 `127.0.0.1:9100` 提供 EDI（仅限本机）。用 SYNWAVE-TOOLS 的检查器读取内容：

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

## 6. 使用 HMI 屏幕

屏幕可以做同样的事，但不能上传台标、设置备用文件和收听。尚未在真实屏幕上试过。

**事前准备：**

- 写入最新发布版本的固件（文件 `synwave-hmi-<version>-esp32p4-complete.bin`），这会擦除屏幕：

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- 屏幕需要 **engineer** 角色的令牌，且服务器上的 PIN 登录必须关闭（出厂即关闭）：PIN 会话只能查看复用。生成令牌并加入 `tokens` 列表：

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**在屏幕上：**

1. **更新：** **设置技术员代码**。
2. **网络：** 数据来源选择 **网络服务器**，填写服务器地址 `https://<host>:8471` 和访问令牌，点 **保存**。
3. 点 **配对：读取证书**，把指纹与设备上的对照，然后点 **一致：信任**。在设备上查看指纹：

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **电台**，标签页 **DAB+流媒体**。
5. **已保存** → **从空白开始**。**名称** 可修改复用名称。
6. **添加电台：** 填名称和地址；**检查音频流**；然后 **保存**。编码、比特率、保护、语言、名称和备用地址在同一窗口。
7. 箭头改变顺序；**已保存** 保存整个复用；**停止输出** 和 **启动输出**。

每条指令都要求确认并输入技术员代码。

## 7. 出现问题时

| 现象 | 检查内容 |
|---|---|
| Studio 不显示网络流电台 | 服务 `synwave-stations` 须在运行（`journalctl -u synwave-stations`） |
| 某个电台无声 | 其地址、备用地址和卡片上的告警；本地地址需要 `private_networks` |
| 没有添加或修改按钮 | 角色须为工程师或管理员 |
| 屏幕只能查看复用 | engineer 角色令牌、PIN 登录关闭、已设置技术员代码 |
| 复用已满或单元超出 | 降低某个比特率或删除一个电台 |

## 8. 使用之前

- 只使用你有权转播的网络流。
- 运行发射机需要许可证，真实标识由主管机构分配。
- 以上内容均未在 SYNWAVE 硬件上验证。
