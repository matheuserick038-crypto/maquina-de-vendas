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
"Imagem N", porque o script de download usa esse número para dar nome ao
arquivo. A primeira mensagem define o estilo para todas, e **o estilo vem da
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

## 3. Baixar

Cole `SKILL/scripts/baixar-imagens-chatgpt.js` na `javascript_tool` da aba da
conversa. Ele baixa as imagens **visíveis** e devolve nome, bytes e tamanho de
cada uma. O ChatGPT tira do DOM as mensagens longe da tela, então:

1. Rode com a conversa no fim (pega as últimas).
2. Role para cima (`computer` `scroll` up, 10 ticks, algumas vezes) e rode de
   novo. O script lembra o que já baixou.
3. Repita até ter todas as N.

Não faça laço de rolagem dentro do script: a aba congela e a chamada estoura o
tempo.

Downloads são uma ação que o usuário precisa ter pedido. O pedido "crie as
imagens e coloque no site" cobre baixar estas imagens; avise que o Chrome pode
abrir janelas de confirmação de download e que ele pode cancelá-las depois que
você copiar os arquivos.

## 4. Copiar para o projeto e otimizar

Os arquivos vão para `~/Downloads`, às vezes como `.tmp` (download esperando
confirmação), já com todos os bytes. Use os bytes que o script devolveu:

```powershell
python "SKILL/scripts/preparar_imagens.py" "<pasta-da-pagina>/img" --downloads 2043625:cena 2408540:fase-1 2441017:fase-2 2284283:fase-3 2412268:resultado 2367895:acesso
```

Rode o Python a partir da sua pasta (não de dentro de Downloads). Ele grava JPG
de 1200 px (~100–160 KB) e uma folha de contato na pasta temporária. **Leia a
folha com o Read** e confira se cada nome caiu na foto certa antes de seguir.

Em projeto React, o destino é `src/assets/` e as imagens entram por `import`.

## 5. Fechar

Recarregue a página no navegador do app, confira as fotos em desktop e celular,
e feche a aba do ChatGPT que você abriu.
