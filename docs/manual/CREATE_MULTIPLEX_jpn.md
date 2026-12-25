<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](CREATE_MULTIPLEX.md) | [Español](CREATE_MULTIPLEX_spa.md) | [Deutsch](CREATE_MULTIPLEX_deu.md) | [Français](CREATE_MULTIPLEX_fra.md) | [Italiano](CREATE_MULTIPLEX_ita.md) | **日本語** | [简体中文](CREATE_MULTIPLEX_zho.md) | [Português](CREATE_MULTIPLEX_por.md)

# 自分の多重（マルチプレックス）を作る

このガイドでは、インターネットラジオ局を集めた DAB+ の多重を、SYNWAVE-STUDIO（Web ブラウザ）または SYNWAVE-HMI の画面で順を追って作ります。

**実際の音声を扱うソフトウェアです。電波の出力はなく、何も送信されません。** できるのは ETI ファイルと EDI ストリームです。Raspberry Pi CM5 上で 10 局を使って試しました。ETI ファイルは増え続けて 100 MB で最初から書き直され、ソフトウェア受信機で復号した 3 局には音がありました。DAB 受信機や送信機では試していません。画面からの編集はシミュレーターでのみ確認しています。

これは 1 つだけの多重で、サーバーの 4 つの DAB 出力（**全出力** ページ、シミュレーション）とは別のものです。

## 1. 必要なもの

| 部分 | バージョン | 役割 |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 以降 | ユーザー管理と、Studio・画面からの命令 |
| SYNWAVE-STUDIO | 0.0.7 以降 | ブラウザの編集画面 |
| SYNWAVE-MUX | 0.0.7 以降 | 放送局サービス：ストリームを受けて符号化し多重化する |
| SYNWAVE-HMI（任意） | 0.0.6 以降 | タッチ画面の編集画面 |
| SYNWAVE-TOOLS | 0.0.4 以降 | ストリーム検査とソフトウェア受信機（コマンド `synwave-tools`）。同じコマンドでインストールされます |

- Debian trixie（arm64）を入れインターネットに接続した Raspberry Pi CM5 と、`git`、`python3`、`openssl`。
- この 10 局の試験では、放送局サービスは CM5 の 4 コアのうち約 2 コアと 1.5 GB のメモリを使いました。局を増やせばさらに必要です。
- 利用を許可されているストリームのアドレス（`http` または `https`）。

## 2. インストール

機器上で次の 1 つの命令を実行すると、サーバー、Studio、放送局サービスの最新の公開版が入ります。

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

最後に `CHECK=PASS` または `CHECK=FAIL` が表示されます。次に最初の管理者のトークンを読み、`https://<host>:8471` を開いてそのトークンでサインインし、**セキュリティ** で **エンジニア** 役割のユーザーを作成してから、トークンのファイルを削除します。

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

証明書は自己署名なので、信頼するまでブラウザが警告します。`--lan` は Studio を自分のネットワークに公開します。インターネットには決して公開しないでください。

放送局サービスは **実験室での試験専用の例として 10 局** を含んで起動します。音声とロゴは各放送局のものです。配布や送信はしないでください。

## 3. 容量

多重の容量は 864 ユニット（CU）で、放送局サービスは最大 32 局です。DAB+、誤り保護 3-A（初期値）の場合：

| ビットレート（kbit/s） | 1 局あたりの CU | このレートで入る局数 |
|---|---|---|
| 32 | 24 | 32 |
| 48 | 36 | 24 |
| 64 | 48 | 18 |
| 80 | 60 | 14 |
| 96（初期値） | 72 | 12 |
| 128 | 96 | 9 |

容量を超える多重は拒否されます。

## 4. Studio で作る

**放送** を開き、2 つのタブがある場合は **放送局（ライブ）** を選びます。エンジニアまたは管理者の役割が必要です。変更はすぐに反映されます。

1. **空から始める：** **新しいマルチプレックス** を押し、**空から作る** を押して確認します。例を先に残すなら、名前を入力して **名前を付けて保存** を押します。
2. **名前を付ける：** **多重の名前を編集**：名前（16 文字まで、アクセントなし）、短い名前（8）、識別子 EId（16 進 4 桁）、国コード ECC（2 桁）。初期値の `E5F0` と `E2` はスペインの実験用識別子です。実際の多重では割り当てられた値を使います。
3. **ストリームを試す：** **追加前にストリームを試す** で、多重に入れる前にレベルを確認できます。
4. **追加する：** **+ 局を追加**。必須は名前とストリームのアドレスだけです。受信機の表示名、短い名前、サービス識別子は名前から作られます。予備アドレス、代替ファイル、曲名がないときの文字、番組の種類、言語、DAB+ か DAB（MPEG Layer II）、チャンネルモード、ビットレート、保護、ロゴも設定できます。**保存** を押し、局ごとに繰り返します。
5. **確認する：** 各カードにレベルメーター、ストリームの曲名、使用中の音源、アラームが出ます。**ここで聴く** でブラウザから聴けます。
6. **並べ替えと調整：** 矢印で順序を変えます。**サブチャンネル** で各サービスの使用量を確認します。
7. **保存する：** **保存した多重** を開き、名前を入力して **名前を付けて保存** を押します。保存した多重はコピーなので、もう一度保存したときだけ変わります。
8. **出力：** **ETI・EDI 出力** で出力先を確認し、UDP または TCP の EDI 出力先を追加できます（追加するまでオフ）。**出力を停止** と **出力を開始** で多重化器を止めたり動かしたりします。

名前、順序、ビットレートを変えると多重化器が再起動し、出力が数秒止まります。Studio は事前に確認します。編集機能は **機能** で個別にオフにできます。

自分のネットワーク内のストリームは、許可するまで拒否されます。

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

**ソースと符号化。** 各局は `http` または `https` のストリーム（MP3、AAC、Ogg、`.pls` や `.m3u` のプレイリスト、HLS）、次に予備アドレス、次に予備ファイルの順に使います。どれも音が出なければ無音になりアラームが出ます。符号化は Opendigitalradio のプログラム ODR-AudioEnc と ODR-PadEnc（Debian のアーカイブからインストール）で DAB+（または DAB、MPEG Layer II）にするか、独自のコマンド（`/etc/synwave/stations.conf` の `encoder = custom`）を使います。ラウドネスは -23 LUFS に向けて揃え、局ごとに切り替えられます。ストリームの曲名はダイナミックラベル、ロゴはスライドとして送ります。

## 5. 受信機なしで確認する

1. **Studio または画面で：** 各局のレベル、ストリームの曲名、再生中のソースが表示され、アラームがないことを確認します。これは符号化器に入る音声の測定で、多重から出るものではありません。

2. **ストリーム：** 多重化器は `/var/lib/synwave-stations/chain` に `out.eti` と `out.edi` を書き出し（どちらも 100 MB で最初から書き直し、読むには `sudo` が必要）、ライブの ETI を `127.0.0.1:9101`、EDI を `127.0.0.1:9100` で提供します（本体からのみ）。検査ツールはアンサンブル、サービス、サブチャンネル、エラーを一覧表示します：

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

3. **音：** ソフトウェア受信機は電波ではなく多重のストリームを受け取り、サービスを一覧表示して 1 つを復号します。EDI を 20 秒録り、サービスを一覧表示して 1 つを WAV ファイルに書き出します。`<name>` は `--list` に表示される名前（受信機に表示される名前、最大 16 文字）です。録音の先頭と末尾の切れ目が EDI エラーとして報告されることがあります。

```bash
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
```

録音、またはライブの多重（Ctrl+C で停止）を本体の音声出力で聞くには：

```bash
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
```

4. **Web ブラウザーで：** SYNWAVE-TOOLS にはプレーヤーもあります。リリース 0.0.4 より新しい機能なので、公開リリースに含まれるまではリポジトリのコピーから実行します。自動では起動しません。サービスを一覧表示して 1 つを再生し、テキスト、画像、レベルを示します。本体で `http://127.0.0.1:8081/` を開き、Ctrl+C で停止します。本体からの接続だけを受け付けます。別のコンピューターから使うには `--web <アドレス>:8081` と `--password-file <ファイル>` を付けます（パスワードは暗号化ではないので、信頼できるネットワークでのみ使ってください）。

```bash
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
```

これで分かるのは、多重の形式が正しく音声を含むことです。変調器、送信機、受信エリア、実際の DAB 受信機の動作については何も分かりません。

## 6. HMI 画面で作る

画面でも同じことができます。ただしロゴのアップロード、代替ファイルの設定、試聴はできません。実物の画面では試していません。

**事前準備：**

- 最新の公開版のファームウェア（`synwave-hmi-<version>-esp32p4-complete.bin`）を書き込みます。画面の内容は消えます。

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- 画面には **engineer** 役割のトークンが必要で、サーバーの PIN サインインはオフ（初期状態）にします。PIN セッションは多重を見ることしかできません。トークンを作り、`tokens` の一覧に追加します。

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**画面での操作：**

1. **更新：** **技術者コードを設定**。
2. **ネットワーク：** データ元に **ネットワークサーバー** を選び、サーバーアドレス `https://<host>:8471` とアクセストークンを入力して **保存** を押します。
3. **ペアリング：証明書を読み取る** を押し、フィンガープリントを機器のものと比べて **一致する：信頼する** を押します。機器側の表示方法：

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **放送局** の **DAB+配信** タブ。
5. **保存一覧** → **空から作る**。**名前** で多重の名前を変えます。
6. **局を追加：** 名前とアドレスを入力し、**ストリーム確認**、**保存** の順に押します。符号化、ビットレート、保護、言語、表示名、予備アドレスも同じ画面にあります。
7. 矢印で順序を変え、**保存一覧** で多重全体を保存し、**出力停止** と **出力開始** を使います。

すべての命令で確認と技術者コードが求められます。

## 7. うまくいかないとき

| 症状 | 確認すること |
|---|---|
| Studio にストリーミング局が出ない | サービス `synwave-stations` が動いていること（`journalctl -u synwave-stations`） |
| 局が無音 | アドレス、予備アドレス、カードのアラーム。ローカルアドレスは `private_networks` が必要 |
| 追加や変更のボタンがない | 役割がエンジニアか管理者であること |
| 画面で多重を見ることしかできない | engineer 役割のトークン、PIN サインインがオフ、技術者コードの設定 |
| 多重が満杯、ユニット超過 | ビットレートを下げるか局を減らす |
| アラーム `CERTIFICATE` | `https` アドレスの証明書が正しくありません。アドレスを直すか、信頼できる場合に限りその局だけ `tls_verify` を無効にします |

## 8. 使う前に

- 再配信の許可があるストリームだけを使ってください。
- 送信機の運用には免許が必要で、実際の識別子は当局が割り当てます。
- SYNWAVE のハードウェアでは何も検証していません。
