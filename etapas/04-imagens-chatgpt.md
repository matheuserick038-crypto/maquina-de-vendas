# Etapa 4 — Imagens no ChatGPT, pelo Chrome do usuário

Objetivo: gerar as fotos da página no ChatGPT em que o usuário já está logado,
trazer cada uma para o projeto já otimizada, sem extensão de navegador e sem
encher a pasta Downloads. Imagem gerada por IA, com pessoa comum, não pode virar
"depoimento" nem "antes e depois".

Tudo roda por `SKILL/scripts/chatgpt_imagem.py`, que opera o Chrome com o
**agent-desktop** (etapa 0): escreve o pedido no campo do ChatGPT, clica em
Enviar, espera a imagem ficar pronta, clica no botão **"Copiar imagem"** do
próprio ChatGPT e salva a imagem copiada como JPG de 1200 px. Testado em nov/2026:
~30–60 s por imagem.

## 1. Abrir o ChatGPT

```powershell
python "SKILL/scripts/chatgpt_imagem.py" --abrir
```

Abre `chatgpt.com` numa **janela própria** do Chrome (o agent-desktop só lê a aba
ativa de cada janela; numa janela só sua, o usuário pode continuar usando o
Chrome dele). Se o script disser que não achou o ChatGPT logado, peça para o
usuário entrar na conta dele nessa janela. Você não digita e-mail nem senha.

## 2. Planejar os pedidos

A lista de imagens sai do roteiro da página (etapa 3): uma imagem para cada
bloco que leva foto, no formato que o layout pede. **O estilo vem da direção de
arte escolhida na etapa 3** (estilo de foto, paleta, cenário, perfil das
pessoas). Não reaproveite o estilo de outra oferta.

Exemplo de um roteiro de página de exercícios (outra oferta terá outra lista;
receitas pedem fotos de pratos, uma página infantil talvez ilustração):

| N | Arquivo | Cena |
|---|---|---|
| 1 | `cena` | o avatar no contexto do problema |
| 2–4 | `fase-1..3` | uma por etapa do método |
| 5 | `resultado` | a conquista do dia a dia |
| 6 | `acesso` | a pessoa usando o produto no celular |

**Um pedido por imagem, sempre com "Imagem N (formato)".** O primeiro pedido
traz o bloco de estilo inteiro; os seguintes dizem "mesmo estilo, mesma pessoa,
mesmo cenário" e a cena nova:

```
Vou te pedir N imagens para uma página de vendas de <produto> para <público>.
Todas no mesmo estilo: <estilo de foto da direção>, <cenário da direção>,
<perfil das pessoas: idade, aparência comum, sem cara de modelo>, paleta <cores
da direção>, SEM nenhum texto, letra, logo ou marca d'água. Gere uma imagem por vez.
Imagem 1 (horizontal 16:9): <primeira cena do roteiro>.
```

`Imagem 2 (horizontal 4:3), mesmo estilo, mesma pessoa e mesmo cenário: <cena>. Sem texto.`

## 3. Gerar e salvar, uma por vez

```powershell
python "SKILL/scripts/chatgpt_imagem.py" "<pedido da Imagem N>" "<pasta-da-pagina>/img" <nome>
```

Saída: `ok: <pasta>/<nome>.jpg (1200x..., ~150 KB)`. Para cada imagem:

1. Rode o script com o pedido.
2. **Olhe a imagem com o Read** antes de pedir a próxima. Mão estranha, texto
   na imagem, rosto deformado ou fora da direção → rode de novo com o mesmo
   nome e um pedido ajustado ("refaça a Imagem N sem ...").
3. Siga para a próxima.

Por que uma por vez: o botão "Copiar imagem" só aparece na **última** resposta
do ChatGPT. O script copia logo depois que a imagem fica pronta.

Se algo falhar:
- **"a imagem não ficou pronta"**: o ChatGPT pode ter recusado o pedido, pedido
  confirmação ou batido o limite de imagens. Leia a conversa
  (`agent-desktop snapshot --window-id <id> --compact`) e ajuste.
- **"não chegou na área de transferência"**: rode só a cópia:
  `python chatgpt_imagem.py --so-copiar "<pasta>/img" <nome>`.
- **Imagem antiga, que já não é a última:** abra a imagem (clique no botão
  "Imagem 1 gerada" daquela resposta) e use o botão de baixar do visualizador,
  ou peça para o ChatGPT reenviar a imagem como nova resposta e copie.
- Gerar imagem consome o limite da conta do usuário no ChatGPT: não gere
  variações à toa.

Tem imagens prontas do usuário (fotos do produto, capa)? Use
`SKILL/scripts/preparar_imagens.py <destino> a.png b.png --nomes capa,foto`
para otimizar no mesmo padrão.

## 4. No projeto

Em HTML puro, as imagens ficam numa pasta `img/` ao lado da página; em projeto
React, em `src/assets/` e entram por `import`. Use `alt` descritivo e
`loading="lazy"` (menos a do topo).

## 5. Fechar

Recarregue a página no navegador do app e confira as fotos em desktop e
celular. Feche a janela do ChatGPT que você abriu (botão "Fechar" da janela por
`agent-desktop find` + `click`; nunca `close-app`, que fecha o Chrome inteiro).
