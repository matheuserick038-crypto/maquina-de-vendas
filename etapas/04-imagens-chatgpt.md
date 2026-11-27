# Etapa 4 — Imagens no ChatGPT, pelo navegador do usuário

Objetivo: gerar as fotos da página (cena, fases, resultado, acesso) no ChatGPT
em que o usuário já está logado, trazer os arquivos para o projeto e deixá-los
leves. Imagem gerada por IA, com pessoa comum, não pode virar "depoimento" nem
"antes e depois".

## 1. Abrir o ChatGPT no Chrome do usuário

O ChatGPT precisa do login dele, então use o **Chrome do usuário**
(`mcp__claude-in-chrome__*`), não o navegador do app nem um navegador headless.
Carregue as ferramentas do Chrome numa chamada só do `ToolSearch`
(`tabs_context_mcp`, `navigate`, `computer`, `javascript_tool`, `find`,
`browser_batch`). Abra `https://chatgpt.com/` numa aba do grupo da tarefa e tire
um print: se aparecer tela de login, peça para ele entrar. Você não digita
e-mail nem senha.

## 2. Pedir as imagens

Uma conversa nova. **Um pedido por mensagem**, cada um começando com
"Imagem N (formato)", porque os scripts usam esse número para achar a imagem. A primeira mensagem define o estilo para todas, e **o estilo vem da
direção de arte escolhida na etapa 3** (estilo de foto, paleta, cenário,
idade e perfil das pessoas). Não reaproveite o estilo de outra oferta.

```
Vou te pedir N imagens para uma página de vendas de <produto> para <público>.
Todas no mesmo estilo: <estilo de foto da direção: ex. fotografia realista,
editorial, luz natural suave | ilustração plana | close de produto em estúdio>,
<cenário da direção>, <perfil das pessoas: idade, aparência comum, sem cara de
modelo>, paleta <cores da direção>, SEM nenhum texto, letra, logo ou marca
d'água. Gere uma imagem por vez.
Imagem 1 (<formato>): <primeira cena do roteiro da página>.
```

E depois, uma por mensagem:
`Imagem 2 (horizontal 4:3), mesmo estilo, mesma pessoa e mesma sala: <fase 1>. Sem texto.`

A lista de imagens sai do roteiro da página (etapa 3): uma imagem para cada
bloco que leva foto, no formato que o layout pede. Exemplo de um roteiro de
página de exercícios (outra oferta terá outra lista):

| N | Arquivo | Cena |
|---|---|---|
| 1 | `cena` | o avatar no contexto do problema |
| 2–4 | `fase-1..3` | uma por etapa do método |
| 5 | `resultado` | a conquista do dia a dia |
| 6 | `acesso` | a pessoa usando o produto no celular |

Numa página de receitas seriam fotos dos pratos; numa de finanças, cenas de
rotina e mockups; numa infantil, talvez ilustração. Siga o produto.

Dicas que funcionam:
- "Mesma pessoa e mesma sala" em todos os pedidos dá unidade à página.
- Tela de celular: peça "sem texto legível" — texto gerado sai embaralhado.
- Gerar leva ~40–60 s por imagem. Enquanto isso, adiante a página.
- Confira cada imagem pelo print antes de pedir a próxima: mão estranha, texto
  na imagem, rosto deformado → peça para refazer aquela.
- O ChatGPT às vezes abre um aviso por cima do campo de mensagem; feche antes de
  clicar no campo.

## 3. Trazer as imagens: copiar, não baixar

**Copie cada imagem para a área de transferência** e salve direto no projeto.
Assim nada vai para a pasta Downloads, não abre janela de download e não ocupa
espaço à toa. Para cada imagem N:

1. Na `javascript_tool` da aba do ChatGPT: `window.__imagemN = N`, depois cole
   `SKILL/scripts/copiar-imagem-chatgpt.js`. Ele acha a imagem do pedido
   "Imagem N (" e copia como PNG.
2. No shell, a partir da sua pasta:
   ```powershell
   python "SKILL/scripts/preparar_imagens.py" "<pasta-da-pagina>/img" --area-de-transferencia <nome>
   ```
   Grava `<nome>.jpg` de 1200 px (~100–160 KB; `--largura` muda) e a folha de
   contato na pasta temporária.

O ChatGPT tira da página as mensagens longe da tela. Se o script disser que não
achou a imagem, role a conversa até ela (`computer` `scroll`) e rode de novo.
Não faça laço de rolagem dentro do script: a aba congela e a chamada estoura o
tempo. Se a cópia der erro de permissão, deixe a aba do ChatGPT em primeiro
plano e tente de novo.

Depois de todas, **leia a folha de contato com o Read** e confira se cada nome
caiu na foto certa.

**Plano B (download):** `SKILL/scripts/baixar-imagens-chatgpt.js` baixa as
imagens visíveis para `~/Downloads` e devolve os bytes de cada uma;
`preparar_imagens.py <destino> --downloads <bytes>:<nome> ...` pega de lá
(até os `.tmp` de download esperando confirmação). O Chrome pode bloquear ou
pedir confirmação de vários downloads; por isso a cópia vem primeiro.

## 4. No projeto

Em HTML puro, as imagens ficam numa pasta `img/` ao lado da página; em projeto
React, em `src/assets/` e entram por `import`. Use `alt` descritivo e
`loading="lazy"` (menos a do topo).

## 5. Fechar

Recarregue a página no navegador do app, confira as fotos em desktop e celular,
e feche a aba do ChatGPT que você abriu.
