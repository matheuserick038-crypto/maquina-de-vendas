# Etapa 3 — Página de vendas

Objetivo: página no ar, rápida no 4G, com a estrutura das ofertas que escalam,
o preço numa fonte só e **sem rastreamento** (pixel e UTM entram na etapa 7).

## 1. Base (card)

- **Projeto que o usuário já tem** (Recomendado se existir): faça uma cópia
  separada para não mexer na página que está no ar. Em repositório git, use
  `git worktree add ../<projeto>-v2 -b <nome-do-branch>`. Tire o rastreamento
  da cópia (procure `fbq`, `pixel`, `utmify`, `gtag`, `capi`, `clarity`) e
  remova os arquivos que só serviam a ele.
- **Modelo da skill:** `SKILL/modelos/pagina/index.html`. HTML e CSS puros, sem
  build, com as seções todas, tema escuro com seções claras alternadas e preço
  no topo do arquivo. Copie para `<oferta>/pagina/` e preencha.

## 2. Estrutura (modelada das ofertas que escalam)

Na ordem. Cada bloco responde a uma pergunta que o visitante faz:

1. **Faixa do topo:** "Oferta especial · de R$ X por R$ Y".
2. **Hero:** headline (resultado + público + tempo + "em casa"), subtítulo com o
   que é o produto, 3 selos curtos (ex.: "120+ aulas em vídeo", "15 a 30 min por
   dia"), botão, linha de garantias. Imagem do produto ao lado.
3. **A cena do dia a dia** (com foto): 4–5 frases que o avatar reconhece em 2 s,
   e a lista "E você já tentou…" com as falsas soluções.
4. **Os motivos** ("Isso acontece por 4 motivos"): o mecanismo. Fecha com "É por
   isso que você precisa de um passo a passo".
5. **O método:** as fases, uma foto por fase.
6. **Conquistas** (com foto): o que muda no dia a dia + botão.
7. **Bônus:** cartões com valor riscado e "grátis", total dos bônus.
8. **Para quem é:** 6 perfis em contexto de vida, nunca doenças.
9. **Depoimentos:** só reais. Sem depoimento real, pule o bloco.
10. **Oferta / recapitulação:** cada item com o valor riscado, total, "de R$ X por
    apenas", parcela em destaque, à vista embaixo, % de desconto, botão,
    "acesso vitalício · compra segura · garantia".
11. **Como funciona o acesso** (com foto): pagar → receber no WhatsApp/e-mail → dar play.
12. **Garantia:** selo, 7 dias, 3 pontos que tiram o risco.
13. **Fechamento:** "Me responda com sinceridade:" + a pergunta do futuro + botão.
14. **Perguntas frequentes:** as objeções do avatar (equipamento, tempo por dia,
    idade/lesão, como recebe, e se não gostar).
15. **Rodapé:** aviso de que não substitui acompanhamento profissional (saúde) e
    que resultados variam.

Botão fixo no rodapé do celular depois do hero, que some na seção da oferta.

## 3. Regras

- **Preço numa fonte só.** No modelo HTML, o bloco `PRECOS` no topo; em projeto
  React, um `pricing.ts`. Total dos itens = soma, desconto = calculado.
- **Checkout vazio é permitido**: enquanto o link não existe, os botões levam
  para a seção da oferta (`#oferta`), nunca para lugar nenhum.
- **Sem notificações falsas de compra** nem contador de "vagas" inventado.
- **Fundos alternados:** escuro → claro → escuro. Seções com fotos que têm
  degradê escuro por cima (cartões de fase, bônus) ficam no escuro; as de texto
  e foto lado a lado ficam bem no claro. No claro, escureça o destaque (teal,
  verde) para continuar legível e use texto branco nos botões.
- **Imagens:** JPG de ~1200 px, `loading="lazy"` (menos a do hero), com `alt`.
- **Compliance de saúde** em todo texto (ver `SKILL.md`).

## 4. Testar antes de publicar

1. Suba localmente. Projeto com build: `npm install` e `npm run dev`, aberto
   pelo `preview_start` (crie `.claude/launch.json` com `npm --prefix <pasta> run
   dev -- --port <porta> --strictPort`). Modelo HTML: `python -m http.server
   <porta> -d <pasta>` na mesma ideia.
2. Confira no navegador do app, em desktop e em `mobile`: sem rolagem lateral
   (`document.documentElement.scrollWidth - innerWidth` = 0), nenhuma imagem
   quebrada, botões numa linha só no celular, preço certo.
3. Confirme que não há script de rastreamento:
   `[...document.scripts].map(s=>s.src).filter(s=>s && !s.includes(location.host))`
   deve voltar vazio (fora fontes).
4. Projeto com build: `npm run build` e o lint precisam passar.

Mostre a página ao usuário (painel do navegador) e ajuste o que ele pedir.

## 5. Publicar (só com o sim do usuário)

Vercel, num **projeto novo** para não substituir a página que já está no ar:

```powershell
cd <pasta-da-pagina>
vercel link --yes --project <nome-do-projeto>
vercel deploy --prod --yes
```

Depois, abra o endereço publicado e repita as checagens do passo 4 lá. Grave a
URL em `maquina.json` → `pagina.url`.

Não faça commit nem push sem o usuário pedir.
