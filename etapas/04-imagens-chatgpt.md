# Etapa 4 — Imagens no ChatGPT, pelo Chrome do usuário

Objetivo: gerar as fotos da página no ChatGPT em que o usuário já está logado e
trazer cada uma para o projeto já otimizada, sem extensão de navegador e sem
encher a pasta Downloads. Imagem gerada por IA, com pessoa comum, não pode virar
"depoimento" nem "antes e depois".

Tudo roda por `SKILL/scripts/chatgpt_imagem.py`, que opera o Chrome com o
**agent-desktop** (etapa 0): escreve o pedido no campo do ChatGPT, clica em
Enviar, espera a imagem nova, clica no **"Copiar imagem"** dela e salva como JPG
de 1200 px.

## Regras (do usuário): não parecer robô

O ChatGPT percebe automação quando o padrão é de máquina.
- **Nada de janela ou sessão nova do navegador.** O script usa a aba do ChatGPT
  que já estiver aberta; só abre **uma aba** se não houver nenhuma.
- **Uma conversa só por oferta.** Todas as imagens saem da mesma conversa, em
  sequência. Não crie conversa nova por imagem e não troque de chat. Guarde o
  link da conversa em `maquina.json` (`imagens.conversa`) e use `--conversa`
  para voltar a ela.
- **Ritmo de gente:** o lote faz pausa de 12–18 s entre pedidos (`--pausa`) e
  para no primeiro erro, em vez de insistir.
- **Sem teste:** não gere imagem só para ver se a automação funciona. Cada
  pedido é uma imagem que vai para a página.

## 1. Planejar os pedidos

A lista de imagens sai do roteiro da página (etapa 3): uma imagem para cada
bloco que leva foto, no formato que o layout pede. **O estilo vem da direção de
arte da etapa 3** (estilo de foto, paleta, cenário, perfil das pessoas). Não
reaproveite o estilo de outra oferta.

Escreva um `pedidos.json` na pasta da oferta:

```json
{
  "destino": "<pasta-da-pagina>/img",
  "conversa": "",
  "ficha": "Vou te pedir 6 imagens para uma página de vendas de <produto> para <público>. Todas no mesmo estilo: <estilo de foto>, <cenário>, <personagem: idade, cabelo, roupa>, paleta <cores>. SEM nenhum texto, letra, logo ou marca d'água. Uma imagem por vez.",
  "imagens": [
    {"nome": "cena", "pedido": "Imagem 1 (horizontal 16:9): <cena do problema>."},
    {"nome": "fase-1", "pedido": "Imagem 2 (horizontal 4:3), mesmo estilo, mesma pessoa e mesmo cenário: <cena>."}
  ]
}
```

- A **ficha** vai só no primeiro pedido; os seguintes dizem "mesmo estilo, mesma
  pessoa, mesmo cenário", porque é a mesma conversa.
- Todo pedido tem **"Imagem N (formato)"**.
- Tela de celular na cena: peça "sem texto legível" (texto gerado sai embaralhado).

## 2. Gerar

Abra a conversa no Chrome do usuário (ou deixe o script abrir uma aba) e rode o
lote, de preferência em segundo plano enquanto você adianta a página:

```powershell
python "SKILL/scripts/chatgpt_imagem.py" --lote "<oferta>/pedidos.json"
```

Saída: uma linha `ok: <pasta>/<nome>.jpg` por imagem e, no fim,
`lote: N de N prontas`. Depois **olhe cada imagem com o Read**. Mão estranha,
texto na imagem, rosto deformado ou fora da direção → peça a correção **na
mesma conversa**, uma imagem por vez:

```powershell
python "SKILL/scripts/chatgpt_imagem.py" "Refaça a Imagem 3 sem <problema>, mesmo estilo." "<pasta>/img" fase-2
```

Se o lote parar:
- **"a imagem não ficou pronta"**: o ChatGPT recusou, pediu confirmação ou a
  conta bateu o limite. Leia a conversa
  (`agent-desktop snapshot --window-id <id> --compact`) e resolva antes de
  continuar; não repita o pedido às cegas.
- **"não achei a conversa na aba ativa"**: o usuário trocou de aba. Peça para
  ele voltar à aba do ChatGPT e rode o lote só com as imagens que faltam.
- **Só a cópia falhou** (a imagem está na conversa): `--so-copiar "<pasta>/img" <nome>`.
- **Imagem demorou mais que a espera:** o ChatGPT às vezes passa de 4 min por
  imagem. Use `--espera 480`; se o lote parou assim, a imagem costuma estar pronta
  na conversa: copie com `--so-copiar` antes de mandar o próximo pedido.
- **"Qual imagem você prefere?"** (o ChatGPT mostra duas versões lado a lado):
  o script espera até estourar o tempo, porque nenhuma das duas tem o botão de
  copiar. Clique em uma delas (`agent-desktop find --window-id <id> --role button
  --name "A imagem 1 é melhor"`, depois `click <ref>`) e rode `--so-copiar`.
- **Logo, ícone ou mascote da marca:** descrever em texto não basta. O ChatGPT
  desenha "de memória" e inventa detalhes diferentes a cada imagem, como estrelas
  no lugar dos óculos ou um perfil quadrado (dez/2026, merch da barbearia:
  22 peças aprovadas saíram com o ícone errado). **Antes do primeiro pedido que
  usa a marca, cole a imagem oficial na conversa** e diga "use exatamente este
  desenho". O script não anexa arquivo, então cole pela área de transferência:
  ```powershell
  Add-Type -AssemblyName System.Windows.Forms, System.Drawing; [System.Windows.Forms.Clipboard]::SetImage([System.Drawing.Image]::FromFile("<icone.png>"))
  ```
  Depois rode `agent-desktop focus <ref do campo "Pergunte ao ChatGPT"> --headed`,
  `agent-desktop press ctrl+v --headed` e mande o pedido com o script, que envia
  junto o anexo que já está no campo. Recorte o ícone do brand kit e deixe-o grande
  (600 px ou mais), sem texto em volta.

**Como a cópia funciona com várias imagens na conversa:** cada imagem tem o seu
botão "Copiar imagem". O script conta os botões antes de enviar, espera aparecer
um a mais e copia o **último**. No Windows, botões idênticos não aceitam clique
pela acessibilidade; aí o script clica pela posição do último botão com
`--headed`: o mouse se move por um instante. Como o clique é pela posição na
**tela**, o script traz o Chrome para a frente só nesse instante e depois devolve
a janela que estava na frente (dez/2026: com o app do Claude maximizado por cima,
o clique caía nele e a cópia falhava). Se falhar, a trava do script
recusa salvar uma imagem repetida e o lote para; nesse caso, peça ao usuário
para clicar ele mesmo em "Copiar imagem" na imagem e rode
`python "SKILL/scripts/preparar_imagens.py" "<pasta>/img" --area-de-transferencia <nome>`.

Tem imagens prontas do usuário (fotos do produto, capa)? Otimize no mesmo
padrão: `python "SKILL/scripts/preparar_imagens.py" <destino> a.png b.png --nomes capa,foto`.

## 3. No projeto

Em HTML puro, as imagens ficam numa pasta `img/` ao lado da página; em projeto
React, em `src/assets/` e entram por `import`. Use `alt` descritivo e
`loading="lazy"` (menos a do topo). Recarregue a página no navegador do app e
confira em desktop e celular.

A aba do ChatGPT fica aberta enquanto a oferta estiver em andamento (pode
precisar de correção depois).
