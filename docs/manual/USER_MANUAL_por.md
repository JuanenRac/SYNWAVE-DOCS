<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](USER_MANUAL.md) | [Español](USER_MANUAL_spa.md) | [Deutsch](USER_MANUAL_deu.md) | [Français](USER_MANUAL_fra.md) | [Italiano](USER_MANUAL_ita.md) | [日本語](USER_MANUAL_jpn.md) | [简体中文](USER_MANUAL_zho.md) | **Português**

# Manual de utilização e instalação do SYNWAVE

**Nada do SYNWAVE foi validado em hardware.** O servidor trabalha sobre um subsistema simulado, nada emite e nenhuma ação descrita aqui inicia uma emissão. Este manual descreve as versões publicadas mais recentes. Para criar passo a passo um multiplex de rádios pela internet: [Crie o seu multiplex](CREATE_MULTIPLEX_por.md).

## 1. As partes

| Parte | Repositório | Para que serve |
|---|---|---|
| Servidor | SYNWAVE-SERVER | Estado, utilizadores, alarmes, programação, RDS, atualizações; HTTP, WebSocket e MQTT |
| Studio | SYNWAVE-STUDIO | Operação e configuração num navegador web |
| Aplicação Android | SYNWAVE-ANDROID | Supervisão e controlo a partir de um telemóvel ou tablet |
| Aplicação para relógio | SYNWAVE-WATCH-ANDROID | Estado, alarmes e avisos num relógio Wear OS |
| Ecrã de parede | SYNWAVE-HMI | Firmware do painel local para um ecrã tátil ESP32-P4 |
| Instalador | SYNWAVE-OS | Instala o servidor e o Studio num módulo de computação |
| Operação | SYNWAVE-INFRA | Assinatura de pacotes, verificação de estado, cópia de segurança |
| Atualizador de código-fonte | SYNWAVE-UPDATER | Obtém e atualiza os repositórios num computador de trabalho |

## 2. O que é preciso

- Para experimentar num computador: Git e Node.js 22.13 ou posterior.
- Para instalar: um Raspberry Pi CM5 com Debian trixie (arm64), rede durante a instalação, Python 3 e OpenSSL.
- Aplicação Android: Android 8.0 ou posterior. Aplicação para relógio: Wear OS 3 (Android 11) ou posterior. Para as compilar são precisos o SDK do Android e um JDK.
- Atualizador de código-fonte: Python 3.10 ou posterior.

## 3. Experimentar num computador

Crie um token e o respetivo resumo. Só o resumo é guardado; conserve o token.

```bash
node -e "const c=require('node:crypto');const t=c.randomBytes(32).toString('base64url');console.log(t, c.createHash('sha256').update(t).digest('hex'))"
```

Escreva, fora do repositório, um ficheiro de segurança com esse resumo:

```json
{
  "tokens": [
    { "actor": "maria", "role": "administrator", "token_sha256": "<SHA-256>" }
  ]
}
```

Arranque o servidor (escuta em `http://127.0.0.1:8470`):

```bash
git clone https://github.com/JuanenRac/SYNWAVE-SERVER.git
cd SYNWAVE-SERVER
npm ci
npm run build
SYNWAVE_SECURITY_FILE=/path/outside/the/repository/security.json \
SYNWAVE_DATA_DIR=/path/outside/the/repository/data \
SYNWAVE_ALLOWED_ORIGINS=http://127.0.0.1:5179 npm start
```

Noutro terminal, arranque o Studio e abra `http://127.0.0.1:5179`:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-STUDIO.git
cd SYNWAVE-STUDIO
npm ci
npm run dev
```

## 4. Instalar num módulo de computação

O instalador foi ensaiado num contentor, **não numa máquina real**. A instalação nunca ativa a RF.

Um único comando instala as versões publicadas mais recentes, incluindo o serviço de estações DAB+:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

À mão:

**Passo 1.** Na máquina, com o seu utilizador:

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

**Passo 2.** Coloque na pasta `~/packages` os seis ficheiros das versões do servidor e do Studio: `synwave-server-X.Y.Z.tgz` e `synwave-studio-X.Y.Z.tgz`, cada um com o seu `.sha256` e `.sig`. O instalador recusa pacotes sem assinatura. A chave pública da assinatura das versões publicadas é `9f82f117a95f161e0aed3801250b510f038ca524f43d83624fc1273050c54bf0`; [como verificar uma transferência](https://github.com/JuanenRac/SYNWAVE-SERVER/blob/main/docs/VERIFYING_DOWNLOADS.md). Para assinar pacotes próprios, use a sua própria chave e o `tools/sign_package.mjs` do SYNWAVE-SERVER.

**Passo 3.** Verifique, leia o plano (segundo comando, não altera nada) e depois instale. `<host>` é o nome ou o endereço que o navegador vai usar. Retire `--https-bind 0.0.0.0` se o Studio só deve ser acedido a partir da própria máquina.

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py verify --packages ~/packages --public-key <public key>
python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0
sudo python3 SYNWAVE-OS/tools/install_cm5.py --packages ~/packages --public-host <host> --public-key <public key> \
  --node-archive "$PWD/$file" --node-sha256 "$(grep " $file\$" SHASUMS256.txt | cut -d ' ' -f 1)" --https --https-bind 0.0.0.0 --apply
```

Os programas ficam em `/opt/synwave`, as definições em `/etc/synwave` e os dados em `/var/lib/synwave/data`. O servidor mantém-se em `127.0.0.1:8470`; o Studio é servido por HTTPS na porta `8471` com um certificado autoassinado, pelo que o navegador avisa até o aceitar (ou forneça o seu com `--tls-cert` e `--tls-key`). A firewall não é alterada: se tiver uma, abra a porta 8471.

**Passo 4.** Abra `https://<host>:8471`, entre com o token do primeiro administrador, crie os seus utilizadores e apague o ficheiro do token:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

O telemóvel e o relógio podem verificar o certificado pela impressão digital:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

## 5. Utilizadores e acesso

Não existe nenhum utilizador nem palavra-passe de fábrica. Um administrador cria os utilizadores na área **Segurança** do Studio (o servidor precisa de uma pasta de dados, que o instalador configura).

| Função | Ler | Reconhecer | Configurar | Silenciar RF | Limpar avarias | Alterar programação | Atualizar |
|---|---|---|---|---|---|---|---|
| viewer | sim | não | não | não | não | não | não |
| operator | sim | sim | não | sim | não | sim | não |
| engineer | sim | sim | sim | sim | não | sim | não |
| service | sim | sim | não | sim | sim | não | sim |
| administrator | sim | sim | não | sim | sim | não | sim |
| auditor | não | não | não | não | não | não | não |

A função `auditor` só lê a auditoria. As palavras-passe têm pelo menos 10 caracteres. Cada utilizador pode ativar a verificação em dois passos (um código de uma aplicação de autenticação) na área Segurança e recebe dez códigos de recuperação de utilização única, mostrados uma só vez. Guarde-os longe do telemóvel que tem a aplicação. Um administrador pode repor a verificação em dois passos de outro utilizador.

## 6. Utilizar o Studio

- **Cabeçalho:** ligação, estado do emissor, condição de RF, utilizador, alarmes críticos e **Pedir silêncio de RF**.
- **Painel:** estado do emissor, referência de tempo, saúde, alarmes ativos, telemetria.
- **Todas as saídas:** até 8 estações FM e 4 multiplexes DAB ao mesmo tempo, cada um ligado ou desligado após confirmação. Tudo é simulado.
- **Emissão:** o multiplex de rádios pela internet ([guia](CREATE_MULTIPLEX_por.md)) e o ficheiro de multiplex da cadeia DAB simulada.
- **FM**, **DAB**, **Amplificador** e alimentação: as leituras, assinaladas quando são simuladas; o nível de saída conforme a hora (saída simulada).
- **RF:** armar e emitir, apenas para um supervisor simulado e só se o servidor o ativar. **Analisador:** o que o analisador de RF recebeu, com níveis relativos.
- **Programação**, **RDS**, **Definições**, nós, **Alarmes**, manutenção, **Segurança** e **Ajuda**. Ainda nada é enviado para um codificador RDS.
- Os perfis não estão implementados; as áreas de validação, sincronismo e rede continuam vazias. O tema e o idioma escolhem-se no cabeçalho.

**Pedir silêncio de RF** apenas silencia. A RF só é mostrada como silenciada quando chega a confirmação; qualquer outra resposta significa que pode não estar silenciada. As leituras que deixam de chegar aparecem como antigas ou desconhecidas, nunca como boas.

"Memorizar neste navegador" mantém a sessão até sair; não use num computador partilhado.

## 7. Aplicação Android

Descarregue `SYNWAVE-ANDROID-<version>.apk` e o seu `.sha256` das versões publicadas do SYNWAVE-ANDROID e instale-o, ou compile uma versão de ensaio e instale-a com a depuração USB ativada:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-ANDROID.git
cd SYNWAVE-ANDROID
./build.sh            # Windows: build.bat
adb install app/build/outputs/apk/debug/app-debug.apk
```

1. Abra a aplicação e escreva o endereço do servidor com a porta, por exemplo `<host>:8471`. Há dois campos: rede do equipamento (Ethernet) e Wi-Fi do ecrã.
2. Com um certificado autoassinado, escreva a sua impressão digital SHA-256.
3. Entre com utilizador e palavra-passe (e o código de utilização única), ou introduza um token, que apenas lê.

Páginas: **Estado** (com o pedido de silêncio de RF), **Programação**, **Alarmes**, **Definições** e **Sistema** (atualizações e cópia de segurança para as funções autorizadas). Cada ordem pede confirmação e nenhuma é guardada para envio posterior. "Lembrar-me" está desligado por omissão. O `http://` sem cifra só é aceite para um endereço de rede privada. A aplicação pode, se ativado, avisar de novos alarmes de erro e críticos, apenas enquanto está aberta. Tem também **Todas as saídas** (8 FM e 4 DAB), o espetro, a página de estações DAB+, o histórico e a página para armar e emitir (simulado).

## 8. Aplicação para relógio

Descarregue `SYNWAVE-WATCH-ANDROID-<version>.apk` das suas versões publicadas, ou compile-a:

```bash
git clone https://github.com/JuanenRac/SYNWAVE-WATCH-ANDROID.git
cd SYNWAVE-WATCH-ANDROID
./build.sh            # Windows: build.bat
adb install wear/build/outputs/apk/debug/wear-debug.apk
```

O relógio entra com utilizador e palavra-passe, com um token, ou recebe a sessão do telemóvel: na aplicação do telemóvel, **Enviar esta sessão para o relógio**. O telemóvel tem de ter a impressão digital do certificado guardada, e as duas aplicações têm de estar assinadas com a mesma chave (as publicadas estão). Antes de entrar mostra a impressão digital: compare-a com a do servidor.

Mostra o estado do emissor, o pedido de silêncio e os alarmes ativos, pode reconhecer alarmes se a função o permitir e tem um botão **PARAR** que pede confirmação. Não pode armar, emitir nem tocar na configuração ou nas avarias. Os avisos com a aplicação fechada são opcionais e verificam mais ou menos de 15 em 15 minutos. **Não é um alarme de segurança.**

## 9. Ecrã de parede

Em hardware só foi experimentado isto: o firmware gravado por USB num ecrã é mostrado e o ecrã responde. As páginas, o toque, a rede, a ligação USB e as atualizações **não foram verificados num ecrã**. É compilado para a Guition JC1060P470C (ESP32-P4). Descarregue `synwave-hmi-<version>-esp32p4-complete.bin` das versões publicadas do SYNWAVE-HMI e grave-o (isto apaga o ecrã):

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

No ecrã escolha o idioma em **Definições** e, em **Rede**, a origem dos dados: ligação USB (por omissão, só estado e silêncio) ou o servidor de rede, com o seu endereço, o token de um `operator` (`engineer` para alterar definições técnicas e o multiplex) e o emparelhamento do certificado pela impressão digital. Defina o código de técnico na página **Atualizar** durante a instalação. Do lado do computador, a ligação USB é assegurada pelo `synwave-hmi-link` do SYNWAVE-HMI ou pelo `hmi-bridge` do SYNWAVE-SERVER (desligado de origem, ver lá `docs/HMI_USB.md`); use um dos dois, nunca os dois.

## 10. Atualizações

Todos os pacotes têm de ter uma assinatura válida. Todas as vias automáticas estão desligadas até as ativar, e nada é instalado sem que uma pessoa o ordene.

### A partir do Studio ou da aplicação Android

Ative uma vez as atualizações na máquina:

```bash
sudoedit /etc/synwave/update.env          # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_UPDATE_GITHUB=1, SYNWAVE_UPDATE_UPLOAD=1
sudoedit /etc/synwave/update-agent.env    # SYNWAVE_UPDATE_PUBLIC_KEY, SYNWAVE_AGENT_ENABLED=1
sudo systemctl enable --now synwave-update.path
sudo systemctl restart synwave-server
```

Depois, como `service` ou `administrator`, em **Manutenção**: obtenha a versão mais recente do GitHub, ou envie um pacote e a sua assinatura; confira o que é mostrado e instale já (no Studio também a uma hora marcada). Cada instalação é confirmada duas vezes, exige o emissor com o silêncio confirmado e desarmado, e deixa-o silenciado. Se a versão nova não responder, a anterior é reposta. Também pode voltar à versão anterior.

### Pela linha de comandos

Coloque os pacotes assinados mais recentes em `~/packages` e execute de novo o comando de instalação da secção 4 (`--node-archive` só é preciso para mudar de Node.js). Para voltar atrás:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py rollback
sudo python3 SYNWAVE-OS/tools/manage_cm5.py rollback --apply
```

### Ecrã de parede

Na página de atualização: a partir do GitHub, ou "Receive a package" e envie com `tools/send_package.py` do SYNWAVE-HMI. É preciso o código de técnico. Uma imagem que não se mantenha em funcionamento é anulada no reinício seguinte.

### Android e relógio

As aplicações não se atualizam sozinhas: descarregue o APK novo e instale-o sobre o anterior.

### Código-fonte num computador de trabalho

O SYNWAVE-UPDATER clona, compila e atualiza um repositório de cada vez. Nenhum repositório é atualizado sem que o escolha.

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

## 11. Cópia de segurança, verificação e desinstalação

A cópia de segurança da máquina **não é cifrada** e contém chaves: guarde-a com o mesmo cuidado que a máquina.

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py create /root/synwave-all.tgz --data
sudo systemctl start synwave-server
python3 SYNWAVE-INFRA/scripts/backup_machine.py check /root/synwave-all.tgz
```

Repor:

```bash
sudo systemctl stop synwave-server
sudo python3 SYNWAVE-INFRA/scripts/backup_machine.py restore /root/synwave-all.tgz --apply
sudo systemctl restart synwave-server synwave-web
```

O servidor oferece ainda a sua própria cópia cifrada em **Manutenção** (frase-passe de 12 caracteres ou mais). A reposição exige o emissor silenciado e desarmado e termina todas as sessões.

Verificação de estado (não altera nada):

```bash
sudo python3 SYNWAVE-INFRA/scripts/doctor.py --online
```

Remover os programas; as definições e os dados ficam, salvo com `--purge`:

```bash
python3 SYNWAVE-OS/tools/manage_cm5.py uninstall
sudo python3 SYNWAVE-OS/tools/manage_cm5.py uninstall --apply
```

## 12. Segurança

- Um estado silenciado ou desarmado mostrado pelo software não é um dispositivo de segurança. A inibição independente por hardware tem a última palavra.
- Um valor em falta ou antigo significa desconhecido.
- Não ligue uma antena, um amplificador ou qualquer carga de RF confiando neste software: nada foi validado em hardware.
- Operar um emissor exige uma licença no seu país.

## 13. Se algo falhar

| Sintoma | O que verificar |
|---|---|
| Não consigo entrar | O resumo do token ou o utilizador; após 10 tentativas erradas num minuto, espere um minuto |
| O Studio não recebe eventos em direto | `SYNWAVE_ALLOWED_ORIGINS` tem de conter o endereço do Studio |
| O servidor não arranca | Uma definição com um valor que não entende; leia `sudo journalctl -u synwave-server` |
| O instalador recusa os pacotes | Falta o `.sha256` ou o `.sig`, ou a chave pública é outra |
| A aplicação não se liga | Porta 8471 aberta, endereço com porta, impressão digital correta |
| Atualização recusada | Leia o motivo: desligada, sem chave pública, assinatura errada ou emissor não silenciado e desarmado |
