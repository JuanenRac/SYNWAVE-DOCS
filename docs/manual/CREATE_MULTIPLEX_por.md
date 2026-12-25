<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

[English](CREATE_MULTIPLEX.md) | [Español](CREATE_MULTIPLEX_spa.md) | [Deutsch](CREATE_MULTIPLEX_deu.md) | [Français](CREATE_MULTIPLEX_fra.md) | [Italiano](CREATE_MULTIPLEX_ita.md) | [日本語](CREATE_MULTIPLEX_jpn.md) | [简体中文](CREATE_MULTIPLEX_zho.md) | **Português**

# Crie o seu multiplex

Este guia cria, passo a passo, um multiplex DAB+ com estações de rádio pela internet, a partir do SYNWAVE-STUDIO (um navegador web) ou do ecrã SYNWAVE-HMI.

**É software com áudio real. Não há saída de rádio: nada é emitido.** O resultado é um ficheiro ETI e um fluxo EDI. Foi experimentado num Raspberry Pi CM5 com dez estações: o ficheiro ETI cresceu e recomeçou aos 100 MB, e três estações descodificadas com o recetor por software tinham som. Não foi experimentado com um recetor DAB nem com um transmissor, e a edição a partir do ecrã só no seu simulador.

É um único multiplex, separado das quatro saídas DAB do servidor (página **Todas as saídas**), que são simuladas.

## 1. O que precisa

| Parte | Versão | O que faz |
|---|---|---|
| SYNWAVE-SERVER | 0.0.8 ou posterior | Utilizadores e ordens do Studio e do ecrã |
| SYNWAVE-STUDIO | 0.0.7 ou posterior | O editor no navegador |
| SYNWAVE-MUX | 0.0.7 ou posterior | O serviço de estações: recebe os streams, codifica-os e multiplexa-os |
| SYNWAVE-HMI (opcional) | 0.0.6 ou posterior | O editor num ecrã tátil |
| SYNWAVE-TOOLS | 0.0.4 ou posterior | O inspetor do fluxo e o recetor por software (comando `synwave-tools`), instalados pelo mesmo comando |

- Um Raspberry Pi CM5 com Debian trixie (arm64) e acesso à Internet, com `git`, `python3` e `openssl`.
- Nesse ensaio com dez estações, o serviço de estações usou cerca de dois dos quatro núcleos da CM5 e 1,5 GB de memória. Mais estações pedem mais.
- Os endereços dos streams (`http` ou `https`) que tem autorização para usar.

## 2. Instalar

Na máquina, um único comando instala as versões publicadas mais recentes, com o servidor, o Studio e o serviço de estações:

```bash
d=$(mktemp -d) && git clone -q --depth 1 https://github.com/JuanenRac/SYNWAVE-OS.git "$d" && sudo python3 "$d/tools/update_cm5.py" --lan --apply
```

Termina com `CHECK=PASS` ou `CHECK=FAIL`. Depois leia o token do primeiro administrador, abra `https://<host>:8471`, entre com ele, crie o seu utilizador com a função **Engenheiro** em **Segurança** e apague o ficheiro do token:

```bash
sudo cat /etc/synwave/first-admin-token
sudo rm /etc/synwave/first-admin-token
```

O certificado é autoassinado, por isso o navegador avisa até confiar nele. `--lan` abre o Studio à sua rede; nunca o abra à Internet.

O serviço de estações arranca com **dez estações de exemplo só para ensaios de laboratório**. O áudio e os logótipos pertencem às respetivas emissoras: não os divulgue nem os emita.

## 3. Capacidade

Um multiplex tem 864 unidades de capacidade (CU) e o serviço aceita no máximo 32 estações. Com DAB+ e proteção 3-A (de fábrica):

| Débito binário (kbit/s) | CU por estação | Estações desse débito que cabem |
|---|---|---|
| 32 | 24 | 32 |
| 48 | 36 | 24 |
| 64 | 48 | 18 |
| 80 | 60 | 14 |
| 96 (de fábrica) | 72 | 12 |
| 128 | 96 | 9 |

Um multiplex que não caiba é recusado.

## 4. Com o Studio

Abra **Emissão** e, se aparecerem os dois separadores, **Estações em direto**. Precisa da função Engenheiro ou Administrador. As alterações aplicam-se de imediato.

1. **Começar vazio:** prima **Novo multiplex**, depois **Começar vazio** e confirme. Para guardar antes os exemplos, escreva um nome e prima **Guardar como**.
2. **Dar-lhe nome:** **Editar o nome do multiplex**: nome (até 16 caracteres, sem acentos), nome curto (8), identificador EId (4 algarismos hexadecimais) e código de país ECC (2). `E5F0` e `E2`, os valores incluídos, são identificadores de laboratório de Espanha; um multiplex real usa os que lhe forem atribuídos.
3. **Testar um stream:** **Testar um stream antes de o adicionar** mostra o seu nível antes de entrar no multiplex.
4. **Adicionar:** **+ Adicionar estação**. Só são precisos o nome e o endereço do streaming; o nome no recetor, o curto e o identificador do serviço saem do nome. Também pode indicar um endereço de reserva, um ficheiro de recurso, o texto para quando o stream não envia título, tipo de programa, idioma, DAB+ ou DAB (MPEG Layer II), modo de canais, débito, proteção e logótipo. Prima **Guardar**. Repita para cada estação.
5. **Verificar:** cada cartão mostra os medidores de nível, o título do stream, a fonte no ar e os alarmes. **Ouvir aqui** reproduz no navegador.
6. **Ordenar e ajustar:** as setas mudam a ordem; **Subcanais** mostra o que cada serviço ocupa.
7. **Conservar:** abra **Multiplexes guardados**, escreva um nome e prima **Guardar como**. Um multiplex guardado é uma cópia: só muda quando o guardar de novo.
8. **Saídas:** **Saídas ETI e EDI** mostra para onde vão e acrescenta outros destinos EDI por UDP ou TCP (desligados até os adicionar). **Parar a saída** e **Arrancar a saída** param e iniciam o multiplexador.

Mudar nomes, ordem ou débito reinicia o multiplexador e corta a saída por alguns segundos; o Studio pergunta antes. Cada função do editor pode ser desligada em **Funções**.

Um stream da sua própria rede é recusado até o permitir:

```bash
sudoedit /etc/synwave/stations.conf      # private_networks = 192.168.1.0/24
sudo systemctl restart synwave-stations
```

**Fontes e codificação.** Cada estação recebe um stream `http` ou `https` (MP3, AAC ou Ogg, uma lista `.pls` ou `.m3u`, ou HLS), depois o endereço de reserva e depois o ficheiro de reserva; se nada soar há silêncio e um alarme. É codificada em DAB+ (ou DAB, MPEG Layer II) com o ODR-AudioEnc e o ODR-PadEnc, programas da Opendigitalradio instalados a partir do arquivo Debian, ou com um comando próprio (`encoder = custom` em `/etc/synwave/stations.conf`). A sonoridade é igualada para -23 LUFS, com um interruptor em cada estação. O título do stream sai como etiqueta dinâmica e o logótipo como diapositivo.

## 5. Verificar sem recetor

1. **No Studio ou no ecrã:** cada estação mostra os seus níveis, o título do stream e a fonte em reprodução, sem alarmes. Isto mede o áudio que entra no codificador, não o que sai do multiplex.

2. **O fluxo:** o multiplexador escreve `out.eti` e `out.edi` em `/var/lib/synwave-stations/chain` (cada um recomeça aos 100 MB; para os ler é preciso `sudo`) e serve ETI em direto em `127.0.0.1:9101` e EDI em `127.0.0.1:9100` (só a partir da própria máquina). O inspetor lista o ensemble, os serviços, os subcanais e os erros:

```bash
systemctl status synwave-stations
sudo synwave-tools inspector /var/lib/synwave-stations/chain/out.eti
```

3. **O som:** o recetor por software recebe o fluxo do multiplex, não um sinal de rádio, lista os serviços e descodifica um. Grave 20 segundos de EDI, liste os serviços e escreva um num ficheiro WAV. `<name>` é o que `--list` mostra (o nome no recetor, até 16 caracteres). O corte no início e no fim da gravação pode aparecer como um erro de EDI.

```bash
sudo apt install netcat-openbsd      # once
timeout 20 nc 127.0.0.1 9100 > ~/synwave.edi
synwave-tools receiver ~/synwave.edi --list
synwave-tools receiver ~/synwave.edi --service "<name>" --wav ~/synwave.wav --meter
```

Para ouvir a gravação, ou o multiplex em direto (Ctrl+C para), na saída de áudio da máquina:

```bash
aplay ~/synwave.wav
nc 127.0.0.1 9100 | synwave-tools receiver - --service "<name>" --pcm - | aplay -f S16_LE -r 48000 -c 2
```

4. **Num navegador web:** o SYNWAVE-TOOLS tem também um leitor. É posterior à versão 0.0.4, por isso, enquanto nenhuma versão publicada o incluir, execute-o a partir de uma cópia do repositório. Nada o arranca sozinho. Lista os serviços e reproduz um, com o texto, a imagem e o nível; abra `http://127.0.0.1:8081/` na máquina e pare-o com Ctrl+C. Só escuta na própria máquina: para o usar a partir de outro computador junte `--web <endereço>:8081` com `--password-file <ficheiro>` (a palavra-passe não é cifra, por isso apenas numa rede de confiança).

```bash
git clone --depth 1 https://github.com/JuanenRac/SYNWAVE-TOOLS.git
sudo apt install libfaad2            # once, for DAB+ sound
PYTHONPATH=SYNWAVE-TOOLS/src python3 -m synwave_tools.player tcp://127.0.0.1:9100
```

Isto mostra que o multiplex está bem formado e leva som. Não diz nada sobre o modulador, um transmissor, a cobertura nem o comportamento de um recetor DAB real.

## 6. Com o ecrã HMI

O ecrã faz o mesmo, exceto carregar um logótipo, definir um ficheiro de recurso e ouvir. Não foi experimentado num ecrã real.

**Antes:**

- Grave o firmware da versão publicada mais recente (ficheiro `synwave-hmi-<version>-esp32p4-complete.bin`); isto apaga o ecrã:

```bash
python -m esptool --chip esp32p4 -p <port> -b 460800 write-flash 0x0 synwave-hmi-<version>-esp32p4-complete.bin
```

- O ecrã precisa de um token com a função **engineer**, e o acesso por PIN tem de estar desligado no servidor (de fábrica): uma sessão com PIN só pode ver o multiplex. Crie o token e acrescente-o à lista `tokens`:

```bash
python3 -c 'import secrets,hashlib; t=secrets.token_urlsafe(32); print(t, hashlib.sha256(t.encode()).hexdigest())'
sudoedit /etc/synwave/security.json      # "tokens": {"actor": "screen", "role": "engineer", "token_sha256": "<SHA-256>"}
sudo systemctl restart synwave-server
```

**No ecrã:**

1. **Atualizar:** **Definir código de técnico**.
2. **Rede:** escolha a origem dos dados **Servidor de rede**, escreva o endereço do servidor `https://<host>:8471` e o token de acesso, e prima **Guardar**.
3. Prima **Emparelhar: ler o certificado**, compare a impressão digital com a da máquina e prima **Coincide: confiar**. Para a ver na máquina:

```bash
openssl x509 -in /etc/synwave/tls/server.crt -noout -fingerprint -sha256
```

4. **Emissoras**, separador **Streaming DAB+**.
5. **Guardados** → **Começar vazio**. **Nome** muda o nome do multiplex.
6. **Adicionar estação:** nome e endereço; **Testar o endereço**; depois **Guardar**. A codificação, o débito, a proteção, o idioma, as etiquetas e o endereço de reserva estão na mesma janela.
7. As setas mudam a ordem; **Guardados** conserva o multiplex inteiro; **Parar saída** e **Arrancar saída**.

Cada ordem pede confirmação e o código de técnico.

## 7. Se algo falhar

| Sintoma | O que verificar |
|---|---|
| O Studio não mostra as estações em streaming | O serviço `synwave-stations` tem de estar a funcionar (`journalctl -u synwave-stations`) |
| Uma estação está muda | O endereço, o de reserva e o alarme no cartão; um endereço local precisa de `private_networks` |
| Não há botão para adicionar ou alterar | A função tem de ser Engenheiro ou Administrador |
| O ecrã só mostra o multiplex | Token com a função engineer, acesso por PIN desligado, código de técnico definido |
| Multiplex cheio ou unidades a mais | Baixe um débito ou retire uma estação |
| Alarme `CERTIFICATE` | O certificado do endereço `https` não é válido: corrija o endereço, ou desligue `tls_verify` só nessa estação se confiar nela |

## 8. Antes de o usar

- Use apenas streams que tenha autorização para retransmitir.
- Operar um transmissor exige uma licença, e os identificadores reais são atribuídos pela sua autoridade.
- Nada disto foi validado em hardware SYNWAVE.
