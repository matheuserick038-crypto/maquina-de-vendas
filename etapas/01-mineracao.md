# Etapa 1 — Mineração

Objetivo: achar ofertas low ticket que **alguém está pagando para manter no
ar**. Anunciante não sustenta anúncio que dá prejuízo. A Biblioteca de Anúncios
não mostra vendas nem gasto, então a mineração lê sinais indiretos, e o relatório
precisa dizer isso: "parece escalado", não "vende muito".

Arquivos desta etapa, em `SKILL/mineracao/`:
- `buscas.md` — frases que funcionam, palavras que enganam, combinações por mercado
- `extrair-biblioteca.js` — lê os anúncios de uma busca e agrupa por site de destino
- `contar-anuncios-dominio.js` — conta os anúncios ativos de um domínio
- `ler-pagina-de-vendas.js` — tira preços, parcelamento, garantia e bônus de uma página

## Regras da mineração

1. **Só site direto.** Fora: anúncio que leva para WhatsApp, Messenger, Direct,
   perfil do Instagram, bot de chat, ou sem link. O extrator já descarta e
   conta; diga o número numa linha.
2. **Toda oferta com nome, preço e valores:** à vista, "de" (âncora),
   parcelamento, cada plano, order bump, upsell, garantia. Sem preço verificado,
   vai para "preço não confirmado", com o motivo.
3. **Link limpo da página de vendas**, sem `utm_*`, `fbclid`, `{{ad.id}}`. O
   link da Biblioteca entra só como "anúncio exemplo".
4. **Ordem:** mais anúncios ativos primeiro; no empate, mais dias no ar.
   **Corte:** 3+ anúncios ativos ou 30+ dias no ar. Abaixo disso, "em teste".
5. **Low ticket:** até ~R$ 67, ~€ 30, ~US$ 20 à vista. Acima, "descartados".

## Passo a passo

### 1. Buscar
Leia `buscas.md`. Buscar pelo tema puro (`mobilidade`) traz imóveis e clínicas;
buscar por **frase de infoproduto + termo do nicho** (`"acesso imediato"
exercícios`) traz ofertas. URL:

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<BR|PT|ES|CL>&q=<busca>&search_type=keyword_unordered&media_type=all
```

Abra no navegador do app (`preview_start` com `url`). Abre sem login. Rode
**pelo menos 5 buscas** por mercado (10+ na mineração completa).

### 2. Extrair
Em cada busca, cole o conteúdo de `extrair-biblioteca.js` na `javascript_tool`.
`get_page_text` volta vazio nessa página; use o script. Em lote, ponha um
`computer` `wait` de 2–3 s entre o `navigate` e o script.

Para economizar contexto em muitas buscas: na primeira, guarde o código em
`sessionStorage.minerarFn`; nas seguintes, rode
`await (new (Object.getPrototypeOf(async function(){}).constructor)(sessionStorage.minerarFn))()`.

### 3. Filtrar
Descarte, com o motivo numa linha: produto físico, serviço local (clínica,
consultório), lançamento ou captação de lead ("desafio gratuito", "entre no
grupo"), ruído de busca.

### 4. Contar os anúncios reais por domínio
Busque o **domínio** de cada candidata na Biblioteca e rode
`contar-anuncios-dominio.js`. O "~N resultados" é o total de anúncios ativos da
oferta. Vários anunciantes no mesmo domínio = afiliados = sinal forte.

- Domínio compartilhado (`kiwify.app`, `go.hotmart.com`, `lovable.app`,
  `netlify.app`, `vercel.app`) ou palavra comum: a contagem mistura produtos.
  Use a soma das buscas e marque com * (parcial).
- Mesmo produto em dois domínios (mesmo título e anunciante): some e liste os dois.

### 5. Preço na página de vendas
Abra cada destino numa aba e rode `ler-pagina-de-vendas.js` (espere 2–3 s antes).
O script acha os números; você dá o sentido lendo o contexto: "R$ 47,00" e
"R$ 8,53" na mesma página é 12x de R$ 8,53, não dois produtos. Sem preço na
página, abra o botão de compra **só para ler** o checkout, sem preencher nada.

### 6. Classificar
- **Direto:** mesmo problema e público do produto que o usuário quer vender.
- **Adjacente:** mesmo tipo de oferta em tema vizinho (serve de estrutura e criativo).
- **Ideia de produto:** low ticket escalado em outro tema.

### 7. Entregar
Relatório em Markdown (no cofre do Obsidian, se houver; senão em
`<oferta>/00_mineracao/AAAA-MM-DD Mineração <nicho> <mercado>.md`):

```markdown
# Mineração <nicho> — <mercado> — <data>

Buscas: ... · <N> anúncios lidos · <X> descartados por irem para WhatsApp/chat · <M> ofertas

> Sinais indiretos. A Biblioteca não mostra vendas nem gasto. Corte: 3+ anúncios ou 30+ dias.

## Ranking
| # | Produto | Anúncios ativos | Dias no ar | Preço | De | Parcelado | Planos / bump | Plataforma | Classe | Link |

## Fichas (uma por oferta do ranking)
### 1. <produto> — <anunciante>
- Link · Anúncios ativos (mais antigo, novos em 7 dias) · Preço e valores
- Planos · Order bump/upsell · Garantia · Formato e entrega
- Promessa central · Gancho e formato dos criativos · Anúncio exemplo
- O que modelar: uma ou duas ações concretas (em versão segura para anúncio)

## Em teste · ## Preço não confirmado · ## Descartados
```

Na conversa, mostre o top 10 e o caminho do arquivo.

## Leitura do ranking (para a etapa 2)

- **Dias no ar pesam mais que número de anúncios.** Muitos anúncios com poucos
  dias pode ser só teste. Um anúncio ativo há 200+ dias é a prova mais forte de
  que a oferta paga a conta.
- **Autor que duplica a própria página** para outro tema (joelho → coluna) é
  sinal de funil que funciona.
- Anote o **preço que os mais escalados cobram**. É a referência da etapa 2.

## Limites
- Só aparecem anúncios ativos. Oferta que escalou e parou não aparece.
- Quem troca todos os criativos toda semana parece nova. Se `novosUltimos7Dias`
  for alto e `diasMaisAntigo` baixo, diga isso na ficha.
- Se a Biblioteca pedir login ou vier em branco, peça ao usuário para entrar no
  painel do navegador. Não fique tentando.
