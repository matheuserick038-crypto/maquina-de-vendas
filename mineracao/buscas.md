# Buscas que funcionam na Biblioteca de Anúncios

## Por que buscar por "estrutura de oferta" e não pelo tema

Testado em 2026-11-26. A busca `mobilidade` no Brasil devolveu imóveis ("mobilidade
urbana"), locadora de carros, clínica de quiropraxia e suplemento para pet. Quase
nada era infoproduto. Já `"acesso imediato" exercícios` devolveu, na primeira
página, guia de dor lombar na Hotmart a R$ 47, "+500 exercícios com elásticos",
"+200 exercícios para idosos" e bibliotecas de exercícios em vídeo, ou seja,
ofertas da mesma família do produto de referência.

A regra: **combine uma frase que só infoproduto usa com um termo do nicho.** A
frase filtra o tipo de negócio, e o termo filtra o assunto. Frases entre aspas
funcionam como frase exata dentro de `keyword_unordered`.

## Montando a URL

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAIS>&q=<BUSCA>&search_type=keyword_unordered&media_type=<TIPO>
```

- `country`: `BR`, `PT`, `ES`, `CL`, `MX`, `AR`, `CO`, `US`... (dá para usar `ALL`)
- `media_type`: `video` para achar criativos de vídeo que dá para modelar; `all` para ver tudo
- `q`: a busca com URL-encode (`%22` = aspas, `%20` = espaço)
- A Biblioteca abre ordenada por impressões totais, o que já ajuda: anúncio com
  muita impressão está recebendo verba.
- A interface aparece no idioma do navegador (português), mesmo pesquisando
  Espanha ou Chile. O extrator entende datas em português, espanhol e inglês.

## Frases-âncora de infoproduto

Use entre aspas, junto com um termo do nicho.

| Português (BR/PT) | Espanhol (ES/CL/LatAm) |
|---|---|
| "acesso imediato" | "acceso inmediato" |
| "garantia de 7 dias" | "garantía de 7 días" |
| "pagamento único" | "pago único" |
| "acesso vitalício" | "acceso de por vida" |
| "em PDF" / "guia em PDF" | "en PDF" / "guía en PDF" |
| "receba no seu e-mail" / "no seu WhatsApp" | "recíbelo en tu correo" |
| "por apenas" | "por solo" / "por sólo" |
| "sem academia" (PT: "sem ginásio") | "sin gimnasio" |
| "sem equipamento" | "sin equipo" / "sin equipamiento" |

## Termos de nicho — exemplo: mobilidade e estabilidade

**Português:** exercícios, mobilidade, alongamento, flexibilidade, postura, dor
lombar, dor nas costas, coluna, joelho, quadril (PT: anca), ombro, travado,
idosos, 50+, pilates em casa, treino em casa, elástico, liberação, desenferrujar.

**Espanhol:** ejercicios, movilidad, estiramientos, flexibilidad, postura, dolor
lumbar, espalda, columna, rodilla, cadera, hombro, rigidez, mayores, adultos
mayores, pilates en casa, entrenamiento en casa, banda elástica.

## Combinações iniciais (rodar estas primeiro)

Brasil (`country=BR`):
1. `"acesso imediato" exercícios`
2. `"acesso imediato" alongamentos exercícios`
3. `"garantia de 7 dias" exercícios em casa`
4. `"pagamento único" exercícios em casa`
5. `"dor lombar" exercícios guia`
6. `exercícios idosos "acesso imediato"`

Portugal (`country=PT`): as mesmas, trocando para o vocabulário europeu quando
fizer diferença (`ginásio`, `anca`). Portugal tem poucos anunciantes locais; muita
oferta lá é brasileira rodando em PT. Isso é normal e serve de referência.

Espanha e Chile (`country=ES` / `country=CL`):
1. `"acceso inmediato" ejercicios`
2. `"acceso inmediato" movilidad`
3. `"garantía de 7 días" estiramientos`
4. `"dolor lumbar" ejercicios guía`
5. `ejercicios adultos mayores "acceso inmediato"`

## Palavras ambíguas (armadilhas já vistas)

- **"alongamento"** sozinho puxa curso de **alongamento de unhas** (testado: metade
  dos resultados de `"acesso imediato" alongamento` era nail designer). Use
  `alongamentos`, ou junte com `exercícios`, `costas`, `corpo`, `idosos`.
- **"mobilidade"** sozinho puxa mobilidade urbana, imóveis, carros e cadeira de
  rodas.
- **"estabilidade"** puxa estabilidade financeira e emprego.
- **"elástico"** puxa moda e acessórios. Use `exercícios com elástico`.

## Viagem (testado em 2026-12-26: BR, MX e CL)

- **Funcionam no Brasil:** `roteiro de viagem pdf`, `ebook viagem`, `"acesso imediato" viagem roteiro`,
  `roteiro dia a dia viagem guia completo`. No Chile e no México, `guia digital viaje`.
- **Enganam:** `planner de viagem` traz agenda de papel; `planilha viagem` traz app de finanças e frota;
  `"acceso inmediato" viaje` traz novela e curso de outro tema; `itinerario día a día` traz agência.
- **Leitura:** guia de um destino só é o que dura no ar; planejador universal ainda estava em teste.
  Muita oferta de viagem é agência ou pacote (serviço): descarte.

## Quando a busca vier fraca

- Menos de ~30 resultados: tire uma palavra do nicho e deixe só a frase-âncora
  com `exercícios`/`ejercicios`.
- Muito ruído (concurso, idioma, pedagogia): é o sinal de que a frase-âncora pegou
  o "tipo de negócio" mas não o assunto. Acrescente um segundo termo do nicho.
- Achou um anunciante forte? Abra a página dele na Biblioteca (busca pelo nome,
  `search_type=page`) para ver **todos** os anúncios ativos dele. É onde aparecem
  as variações de criativo e os outros produtos da esteira.
