<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | [Italiano](USER_MANUAL_ita.md) | **日本語** | [简体中文](USER_MANUAL_zho.md) | [Português](USER_MANUAL_por.md)

# SYNWAVE 利用・インストールマニュアル

**SYNWAVE はまだ一切ハードウェアで検証されていません。** サーバーはシミュレーションされたサブシステム上で動作し、何も送信されず、ここに記載する操作で送信が始まることもありません。このマニュアルは最新の公開版を説明しています。インターネットラジオの多重を順を追って作るには：[自分の多重を作る](CREATE_MULTIPLEX_jpn.md)。

## 1. 構成

| 部分 | リポジトリ | 役割 |
|---|---|---|
| サーバー | SYNWAVE-SERVER | 状態、ユーザー、アラーム、番組表、RDS、更新。HTTP、WebSocket、MQTT |
| Studio | SYNWAVE-STUDIO | Web ブラウザーでの操作と設定 |
| Android アプリ | SYNWAVE-ANDROID | スマートフォンやタブレットからの監視と操作 |
| ウォッチアプリ | SYNWAVE-WATCH-ANDROID | Wear OS ウォッチでの状態、アラーム、通知 |
| 壁面画面 | SYNWAVE-HMI | ESP32-P4 タッチディスプレイ用ローカルパネルのファームウェア |
| インストーラー | SYNWAVE-OS | コンピュートモジュールにサーバーと Studio を導入 |
| 運用 | SYNWAVE-INFRA | パッケージ署名、状態確認、バックアップ |
| ソース更新ツール | SYNWAVE-UPDATER | 作業用コンピューターでリポジトリを取得・更新 |

## 2. 必要なもの

- 1 台のコンピューターで試す場合: Git と Node.js 22.13 以降。
- インストールする場合: Debian trixie (arm64) を入れた Raspberry Pi CM5、インストール中のネットワーク接続、Python 3 と OpenSSL。
- Android アプリ: Android 8.0 以降。ウォッチアプリ: Wear OS 3 (Android 11) 以降。ビルドには Android SDK と JDK が必要です。
- ソース更新ツール: Python 3.10 以降。

## 3. 1 台のコンピューターで試す

トークンとそのダイジェストを作ります。保存されるのはダイジェストだけなので、トークンは控えておいてください。

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

そのダイジェストを書いたセキュリティファイルを、リポジトリの外に作ります。

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

サーバーを起動します (`http://127.0.0.1:8470` で待ち受けます)。

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

別の端末で Studio を起動し、`http://127.0.0.1:5179` を開きます。

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. コンピュートモジュールへのインストール

インストーラーはコンテナー内で予行しただけで、**実機では実行していません**。インストールで RF が有効になることはありません。

次の 1 つの命令で、DAB+ 放送局サービスを含む最新の公開版がインストールされます。

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

手動の場合：

**手順 1.** 対象機で、自分のユーザーとして実行します。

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

**手順 2.** サーバーと Studio のリリースの 6 ファイルを `~/packages` フォルダーに置きます。`synwave-server-X.Y.Z.tgz` と `synwave-studio-X.Y.Z.tgz`、それぞれの `.sha256` と `.sig` です。署名のないパッケージは拒否されます。公開されているリリースの署名の公開鍵は `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0` です。[ダウンロードの確認方法](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md)。自分のパッケージに署名する場合は、自分の鍵と SYNWAVE-SERVER の `tools/sign_package.mjs` を使ってください。

**手順 3.** 検証し、計画を確認してから (2 番目のコマンドは何も変更しません) インストールします。`<host>` はブラウザーが使う名前またはアドレスです。Studio に本体からのみ接続させる場合は `--https-bind 0.0.0.0` を外します。

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

プログラムは `/opt/synwave`、設定は `/etc/synwave`、データは `/var/lib/synwave/data` に置かれます。サーバーは `127.0.0.1:8470` のままで、Studio は自己署名証明書の HTTPS (ポート `8471`) で配信されるため、信頼するまでブラウザーが警告します (`--tls-cert` と `--tls-key` で自分の証明書も指定できます)。ファイアウォールは変更しないので、使っている場合はポート 8471 を自分で開けてください。

**手順 4.** `https://<host>:8471` を開き、最初の管理者のトークンでサインインし、ユーザーを作成してトークンのファイルを削除します。

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

スマートフォンとウォッチは、次の指紋で証明書を確認できます。

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. ユーザーとサインイン

初期ユーザーや初期パスワードはありません。管理者が Studio の **セキュリティ** 画面でユーザーを作成します (サーバーにはデータフォルダーが必要で、インストーラーが設定します)。

| ロール | 閲覧 | 確認 | 設定 | RF ミュート要求 | 故障解除 | 番組表の変更 | 更新 |
|---|---|---|---|---|---|---|---|
| viewer | 可 | 不可 | 不可 | 不可 | 不可 | 不可 | 不可 |
| operator | 可 | 可 | 不可 | 可 | 不可 | 可 | 不可 |
| engineer | 可 | 可 | 可 | 可 | 不可 | 可 | 不可 |
| service | 可 | 可 | 不可 | 可 | 可 | 不可 | 可 |
| administrator | 可 | 可 | 不可 | 可 | 可 | 不可 | 可 |
| auditor | 不可 | 不可 | 不可 | 不可 | 不可 | 不可 | 不可 |

`auditor` 役割は監査記録だけを読みます。 パスワードは 10 文字以上です。各ユーザーはセキュリティ画面で 2 段階認証 (認証アプリのコード) を有効にでき、一度だけ使えるリカバリーコードが 10 個、一度だけ表示されます。認証アプリのある端末とは別に保管してください。管理者は他のユーザーの 2 段階認証をリセットできます。

## 6. Studio の使い方

- **ヘッダー:** 接続、送信機の状態、RF の状態、ユーザー、重大アラーム、**RF ミュートを要求**。
- **ダッシュボード:** 送信機の状態、時刻基準、健全性、有効なアラーム、テレメトリー。
- **全出力:** 最大 8 局の FM と 4 つの DAB 多重を同時に扱い、それぞれ確認のうえオン・オフできます。すべてシミュレーションです。
- **放送:** インターネットラジオの多重（[ガイド](CREATE_MULTIPLEX_jpn.md)）と、シミュレーションの DAB チェーン用の多重ファイル。
- **FM**、**DAB**、**電力増幅器**、電源: 測定値（シミュレーションの場合はその表示付き）と、時刻による出力レベル（シミュレーション出力）。
- **RF:** アーミングと送出。サーバーが有効にした場合だけ、シミュレーションの監視部に対してのみ行います。**アナライザー:** RF アナライザーの受信内容（相対レベル）。
- **番組**、**RDS**、**設定**、ノード、**アラーム**、保守、**セキュリティ**、**ヘルプ**。RDS エンコーダーにはまだ何も送りません。
- プロファイルは未実装で、検証、同期、ネットワークの画面はまだ空です。テーマと言語はヘッダーで選びます。

**RF ミュートを要求** はミュートするだけです。確認が届いて初めて RF はミュート済みと表示されます。それ以外の表示は、ミュートされていない可能性を意味します。届かなくなった測定値は「古い」または「不明」と表示され、正常とは表示されません。

「このブラウザーに記憶する」はサインアウトするまでサインインを保持します。共用コンピューターでは使わないでください。

## 7. Android アプリ

SYNWAVE-ANDROID の公開版から `SYNWAVE-ANDROID-<version>.apk` と `.sha256` を取得してインストールします。テスト版をビルドし、USB デバッグを有効にしてインストールすることもできます。

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. アプリを開き、サーバーのアドレスをポート付きで入力します (例: `<host>:8471`)。入力欄は、機器ネットワーク (Ethernet) と画面の Wi-Fi の 2 つです。
2. 自己署名証明書の場合は SHA-256 指紋を入力します。
3. ユーザー名とパスワード (とワンタイムコード) でサインインするか、閲覧のみのトークンを入力します。

ページは **状態** (RF ミュート要求あり)、**番組**、**アラーム**、**設定**、**システム** (権限のあるロールは更新とバックアップ) です。すべての命令は確認を求め、後で送るために保存される命令はありません。「ログイン情報を保存」は初期状態でオフです。暗号化されない `http://` はプライベートネットワークのアドレスにのみ使えます。アプリを開いている間だけ、新しいエラーと重大アラームの通知を任意で有効にできます。ほかに **全出力**（FM 8、DAB 4）、スペクトラム、DAB+ 放送局のページ、履歴、アーミングと送出のページ（シミュレーション）があります。

## 8. ウォッチアプリ

公開版から `SYNWAVE-WATCH-ANDROID-<version>.apk` を取得するか、ビルドします。

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

ウォッチはユーザー名とパスワードかトークンでサインインするか、スマートフォンのセッションを引き継ぎます。スマートフォンのアプリで **このセッションを時計に送る** を使います。スマートフォンに証明書の指紋が保存されていること、両アプリが同じ鍵で署名されていること (公開版は同じ鍵です) が必要です。サインイン前に指紋が表示されるので、サーバーのものと比べてください。

送信機の状態、ミュート要求、有効なアラームを表示し、ロールが許せばアラームを確認できます。確認を求める **停止** ボタンもあります。アーミングや送出はできず、設定や故障には触れられません。アプリを閉じた状態の通知は任意で、約 15 分ごとに確認します。**安全警報ではありません。**

## 9. 壁面画面

ベンチで確認できたのは次のことだけです。USB でディスプレイに書き込んだファームウェアは起動してページを表示し、ディスプレイは応答します。ネットワーク、USB 接続、更新は **実機では確認していません**。Guition JC1060P470C (ESP32-P4) 向けにビルドされています。SYNWAVE-HMI の公開版から `synwave-hmi-<version>-esp32p4-complete.bin` を取得して書き込みます (ディスプレイの内容は消えます)。

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

画面の **設定** で言語を選び、**ネットワーク** でデータ元を選びます。USB 接続 (既定、状態とミュートのみ) か、ネットワークサーバー (アドレス、`operator` のトークン、技術設定や多重を変える場合は `engineer`、証明書の指紋によるペアリング) です。インストール時に **更新** ページで技術者コードを設定してください。コンピューター側の USB 接続は、SYNWAVE-HMI の `synwave-hmi-link` か SYNWAVE-SERVER の `hmi-bridge` が担当します（後者は出荷時は無効。同リポジトリの `docs/HMI_USB.md` を参照）。どちらか一方だけを動かし、両方は動かさないでください。

## 10. 更新

すべてのパッケージに有効な署名が必要です。自動の経路は有効にするまですべてオフで、人が指示しない限り何もインストールされません。

### Studio または Android アプリから

対象機で一度だけ更新を有効にします。

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

その後 `service` か `administrator` で **メンテナンス** を開き、GitHub から最新版を取得するか、パッケージと署名をアップロードし、表示内容を確認してインストールします (Studio では時刻の指定もできます)。毎回 2 回の確認が必要で、送信機がミュート確認済みかつディスアーム状態でなければならず、実行後もミュートのままです。新版が応答しなければ旧版に戻ります。手動で前のバージョンに戻すこともできます。

### コマンドラインから

新しい署名済みパッケージを `~/packages` に置き、4 章のインストールコマンドをもう一度実行します (`--node-archive` は Node.js を替えるときだけ必要です)。戻すには次を実行します。

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### 壁面画面

更新ページで GitHub から取得するか、"Receive a package" を選んで SYNWAVE-HMI の `tools/send_package.py` で送ります。技術者コードが必要です。安定して起動し続けないイメージは次の再起動で元に戻ります。

### Android とウォッチ

アプリは自動更新しません。新しい APK を取得して上書きインストールしてください。

### 作業用コンピューターのソース

SYNWAVE-UPDATER は一度に 1 つのリポジトリをクローン、ビルド、更新します。選んでいないリポジトリが更新されることはありません。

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

## 11. バックアップ、状態確認、削除

本体のバックアップは **暗号化されず**、鍵を含みます。本体と同じ注意で保管してください。

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

復元:

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

サーバーは **メンテナンス** で独自の暗号化バックアップも提供します (パスフレーズは 12 文字以上)。その復元には送信機がミュートかつディスアーム状態である必要があり、全セッションが終了します。

状態確認 (何も変更しません):

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

プログラムの削除。`--purge` を付けない限り設定とデータは残ります。

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. 安全

- ソフトウェアが表示するミュートやディスアームは安全装置ではありません。最終的な権限は独立したハードウェアの遮断にあります。
- 欠けている値や古い値は「不明」を意味します。
- このソフトウェアを頼りにアンテナ、増幅器、RF 負荷を接続しないでください。ハードウェアでの検証は一切されていません。
- 送信機の運用には、お住まいの国の免許が必要です。

## 13. うまくいかないとき

| 症状 | 確認する点 |
|---|---|
| サインインできない | トークンのダイジェストまたはユーザー。1 分間に 10 回失敗したら 1 分待つ |
| Studio にイベントが届かない | `SYNWAVE_ALLOWED_ORIGINS` に Studio のアドレスが必要 |
| サーバーが起動しない | 解釈できない設定値。`sudo journalctl -u synwave-server` を確認 |
| パッケージが拒否される | `.sha256` か `.sig` がない、または公開鍵が違う |
| アプリが接続できない | ポート 8471、ポート付きのアドレス、正しい指紋 |
| 更新が拒否される | 理由を確認: 無効、公開鍵なし、署名不正、送信機が静止状態でない |
