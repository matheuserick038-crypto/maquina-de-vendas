# Etapa 0 — Preparação

Objetivo: descobrir o que já está instalado e configurado, criar a pasta da
oferta e não travar no meio do caminho por falta de uma ferramenta.

## 1. Checar ferramentas (um comando só)

```powershell
python --version; ffmpeg -version | Select-Object -First 1; node --version; npm --version; vercel --version; agent-desktop version; gh --version | Select-Object -First 1; python -c "import edge_tts, PIL; print('edge-tts e Pillow ok')"
```

| Ferramenta | Para quê | Se faltar |
|---|---|---|
| Python 3.10+ | kit de criativos, conversão de imagens | `winget install Python.Python.3.12` |
| ffmpeg | montar os vídeos | `winget install Gyan.FFmpeg` |
| edge-tts, Pillow | voz grátis, imagens | `python -m pip install edge-tts pillow` |
| Node + npm | página de vendas com build | `winget install OpenJS.NodeJS.LTS` |
| Vercel CLI | publicar a página | `npm i -g vercel` e `vercel login` (o usuário faz o login) |
| agent-desktop | operar o Chrome do usuário (ChatGPT, Pixabay, painel da plataforma) sem extensão | `npm install -g agent-desktop --allow-scripts=agent-desktop`, depois `agent-desktop status` |
| gh | só se for versionar no GitHub | opcional |

Instalar programa muda o computador do usuário: liste o que falta e pergunte
antes de instalar. Rede: `pip install`, voz grátis e downloads do Pixabay
precisam de internet; se o shell estiver em sandbox e der erro de DNS
(`getaddrinfo failed`), rode fora do sandbox.

## 2. Criar a pasta da oferta

```powershell
python "$KIT/criar_oferta.py" "Nome da oferta"
```

Cria `~/Documents/Ofertas/<Nome>/` com as pastas do kit (`01_prontos`,
`02_brutos`, `04_imagens`, `07_roteiros`...). Acrescente nela o `maquina.json`
(modelo no `SKILL.md`).

## 3. Chaves e conexões (só o que a oferta vai usar)

### Pixabay (b-roll dos criativos) — necessário na etapa 5

Veja se já existe: `python -c "import sys; sys.path.insert(0, r'<KIT>'); from comum import config; print('ok' if config('PIXABAY_API_KEY') else 'falta')"`.

Se faltar, ofereça buscar a chave no Chrome do usuário (card: "Pego a chave do
Pixabay no seu Chrome?" — Sim, pegue (Recomendado) / Eu mesmo colo a chave /
Pular, uso só meus vídeos). Com o sim:

```powershell
python "SKILL/scripts/chave_pixabay.py"
```

O script abre `pixabay.com/api/docs/` numa janela própria do Chrome, lê a chave
pelo agent-desktop e grava `PIXABAY_API_KEY` em `~/.config/editar-criativo/.env`
sem mostrar o valor (só os 4 últimos caracteres).

- **"O Chrome não está logado no Pixabay":** diga ao usuário para entrar (ou
  criar a conta grátis) na janela que abriu. Criar conta e fazer login são com
  ele: você não preenche e-mail, senha nem código. Quando ele avisar, rode o
  script de novo.
- Depois, feche a janela do Pixabay que você abriu.
- Teste: `python "$KIT/buscar_midias.py" "<pasta_oferta>" "stretching" --qtd 1 --listar`.

Pexels é opcional (`PEXELS_API_KEY`). Em nov/2026 o Pexels pausou chaves novas;
o kit funciona só com o Pixabay.

### ElevenLabs (voz mais natural) — opcional

Se o usuário tiver conta, a chave fica no mesmo `.env` (`ELEVENLABS_API_KEY=`,
`ELEVENLABS_VOICE_ID=` opcional). Ofereça abrir o arquivo no Bloco de Notas
para ele colar: `notepad "$env:USERPROFILE\.config\editar-criativo\.env"`.

### Plataforma de produto — etapa 6

Não conecte agora. A conexão (MCP da Ticto, Cakto ou Hotmart) é feita na etapa
6, depois que o usuário escolher a plataforma.

## 4. Fechar a etapa

Mostre uma tabela curta: ferramenta → ok / falta / instalada agora. Grave no
`maquina.json` e abra o card da etapa seguinte.
