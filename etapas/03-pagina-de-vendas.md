# Etapa 3 — Página de vendas

Objetivo: uma página **feita para este produto**, que converte, abre rápido no
4G, tem o preço numa fonte só e nasce **sem rastreamento** (pixel e UTM entram
na etapa 7).

Não existe modelo de página para copiar. Existem duas bases, e as duas são
princípios, não visual:
- `SKILL/referencias/blocos-de-conversao.md` — as perguntas que a página
  responde, as formas possíveis de cada bloco e a ordem por nível de consciência.
- `SKILL/referencias/direcao-de-arte.md` — como ler o produto e criar uma
  direção visual própria para ele.

Leia os dois antes de começar.

## 1. Card da etapa

1. **Base técnica:** Projeto que o usuário já tem (cópia separada) / Página nova
   do zero.
2. **Direção visual:** 2 ou 3 direções criadas para este produto (seção 3),
   com `preview` em cada opção.
3. **Publicar onde:** Vercel, num endereço novo (Recomendado) / Só local por enquanto.

Pergunte 1 e 3 juntas; a 2 vem depois da leitura do produto (seção 2), num
card próprio.

## 2. Ler o produto e montar o roteiro da página

Com o `maquina.json` (promessa, preço, avatar, entregáveis) e as fichas da
mineração:

1. Responda as 6 perguntas de "Ler o produto" (`direcao-de-arte.md`, item 1).
2. Defina o **nível de consciência** do público e escolha a ordem dos blocos
   (`blocos-de-conversao.md`). Corte os blocos que não servem a este produto
   (sem especialista real → sem bloco de autoridade; sem depoimento real → sem
   prova; produto de R$ 10 → talvez sem bônus).
3. Para cada bloco que fica, escolha **a forma** que combina com o produto
   (fases com foto, linha do tempo, prints da área de membros, tabela de
   planos...).
4. Escreva o texto de cada bloco com as palavras do avatar.

Mostre ao usuário o roteiro em tabela curta (bloco → forma → ideia do texto)
antes de construir. É mais barato mudar a estrutura aqui do que no código.

## 3. Direção de arte

Monte 2 ou 3 direções diferentes de verdade (paleta com hex, fontes, clima,
como fica o hero, claro/escuro) e pergunte no card. Recomende uma ligando ao
público e à emoção da compra. Depois da escolha, escreva os tokens (cores com
função, fontes, raio, sombra, estilo de foto) e use só eles no CSS.

As imagens da etapa 4 seguem essa direção: o estilo de foto, a paleta e o
cenário do prompt saem daqui.

## 4. Construir

- **Projeto que o usuário já tem:** cópia separada para não mexer na página que
  está no ar (em git: `git worktree add ../<projeto>-v2 -b <branch>`). Tire o
  rastreamento da cópia (procure `fbq`, `pixel`, `utmify`, `gtag`, `capi`,
  `clarity`). Aproveite a técnica e os componentes; o visual segue a direção
  escolhida, não o da página antiga, a menos que o usuário peça para manter.
- **Página nova:** HTML + CSS (um arquivo, sem build) resolve a maioria das
  páginas low ticket e é a mais rápida. Use framework só se o usuário já
  trabalha com um ou a página pedir interação de verdade (quiz, calculadora).

Em qualquer caso:
- **Preço numa fonte só.** Um bloco de configuração no topo (ou um
  `pricing.ts`) com à vista, âncora, parcelas, valor da parcela, link do
  checkout e itens da recapitulação; o total e o desconto são calculados. O
  resto da página lê dali. Exemplo mínimo:
  ```js
  const PRECOS = { aVista: 67, ancora: 147, parcelas: 12, valorParcela: 6.93,
    checkout: "", itens: [["Produto", 97], ["Bônus 1", 25]] };
  // total = soma dos itens; desconto = 1 - aVista/ancora; checkout vazio => botões vão para #oferta
  ```
- **Checkout vazio é permitido:** enquanto o link não existe, os botões levam
  para a seção da oferta, nunca para lugar nenhum.
- **Sem notificação falsa de compra**, sem contador de vagas inventado, sem
  depoimento que não seja real.
- **Fundos e contraste:** se alternar seções claras e escuras, as seções com
  fotos que têm degradê escuro por cima ficam no escuro. No claro, escureça a
  cor de destaque para continuar legível.
- **Imagens:** ~1200 px, leves, `loading="lazy"` (menos a do hero), com `alt`.
- **Compliance do nicho** em todo texto.

## 5. Testar antes de publicar

1. Suba localmente e abra no navegador do app (`preview_start`; crie
   `.claude/launch.json` com o comando do servidor — `npm --prefix <pasta> run
   dev -- --port <porta> --strictPort` para projeto com build, `python -m
   http.server <porta> -d <pasta>` para HTML puro).
2. Desktop e `mobile`: sem rolagem lateral
   (`document.documentElement.scrollWidth - innerWidth` ≤ 0), nenhuma imagem
   quebrada, botões numa linha só no celular, preço certo em todos os lugares.
3. Sem script de rastreamento:
   `[...document.scripts].map(s=>s.src).filter(s=>s && !s.includes(location.host))`
   vazio (fora fontes).
4. Projeto com build: `npm run build` e o lint passam.
5. **Anti-repetição:** compare com a última página feita pela skill. Mesma
   paleta, mesmas fontes e mesmo hero = refazer a direção.

Mostre ao usuário no painel do navegador e ajuste o que ele pedir.

## 6. Publicar (só com o sim do usuário)

Vercel, num **projeto novo**, para não substituir uma página que já está no ar:

```powershell
cd <pasta-da-pagina>
vercel link --yes --project <nome-do-projeto>
vercel deploy --prod --yes
```

Abra o endereço publicado e repita as checagens do passo 5 lá. Grave a URL e a
direção escolhida em `maquina.json` (`pagina.url`, `pagina.direcao`).

Não faça commit nem push sem o usuário pedir.

## Não entregue o produto na página

Regra do usuário (27/12/2026): a página não pode mostrar quase tudo que vem dentro, porque a pessoa já leva o
conteúdo sem comprar. Use miniaturas pequenas com a parte de baixo desfocada **na própria imagem** (não por CSS) e uma única
amostra parcial. Nada de abrir a folha inteira, gabarito ou bônus completo, e não publique esses arquivos junto.
