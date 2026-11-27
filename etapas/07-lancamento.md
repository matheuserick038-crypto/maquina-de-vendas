# Etapa 7 — Pronto para anunciar

Objetivo: fechar as pontas soltas e entregar ao usuário uma lista curta do que
falta ele fazer para subir a campanha.

## 1. Card da etapa

1. "Já posso instalar o rastreamento na página?" — Sim, tenho o ID do pixel
   (Recomendado) / Depois, deixa sem por enquanto
2. "Quer o plano da primeira campanha?" — Sim / Não, eu monto

## 2. Rastreamento (só agora, só com os IDs do usuário)

Peça os IDs (não são segredo): ID do pixel da Meta e, se ele usar, o pixel e o
script de UTM da UTMify (ou outra ferramenta de atribuição). Token da API de
Conversões é segredo: não peça no chat; vai na variável de ambiente da Vercel
(Settings → Environment Variables), e quem cola é o usuário.

- Pixel da Meta: snippet base no `<head>` com `PageView`. O evento de compra
  fica com a plataforma (Ticto, Cakto e Hotmart disparam a compra no checkout
  quando o pixel está configurado nelas — confira no painel da plataforma).
- UTMs: o script de UTM precisa propagar `utm_*` e `fbclid` para o link do
  checkout, senão a venda chega sem saber de qual anúncio veio.
- Republique (com o sim) e confira no navegador: `window.fbq` existe e o link do
  checkout recebe os parâmetros ao abrir a página com `?utm_source=teste`.

## 3. Checklist final

Mostre como lista e marque o que já está feito:

- [ ] Página publicada, abre no celular, sem rolagem lateral
- [ ] Preço e parcela da página = checkout
- [ ] Botões levam ao checkout certo
- [ ] Pixel instalado e testado (ou decisão de ficar sem, registrada)
- [ ] Produto, oferta e checkout criados na plataforma
- [ ] Área de membros com todos os arquivos enviados (lista da etapa 6)
- [ ] Compra de teste feita **pelo usuário** e acesso recebido
- [ ] Lote de criativos em `01_prontos` + CSV com os nomes
- [ ] Domínio verificado no Gerenciador de Negócios (se for usar domínio próprio)

## 4. Plano da primeira campanha (se pedido)

Uma sugestão simples, não uma ordem — orçamento e estrutura são decisão dele:
- Objetivo Vendas, evento Compra, uma campanha, um conjunto com público aberto
  no país do mercado, 5 a 10 criativos do lote no mesmo conjunto.
- Nome dos anúncios = id do criativo (o CSV do lote), para cruzar com o
  relatório depois.
- Critério de leitura: custo por compra contra o preço do produto. CTR alto sem
  venda aponta para página ou preço; CTR baixo com venda boa aponta para o gancho
  (nova rodada de criativos no modo Modelagem com ganchos novos).

Não crie campanha, não mexa no Gerenciador e não gaste dinheiro: subir a
campanha é com o usuário.

## 5. Encerrar

Atualize o `maquina.json` (`etapa_atual: 7`, `pendencias` com o que ficou com o
usuário). Se houver cofre do Obsidian, salve um resumo da oferta (produto,
preço, links da página e do checkout, pasta dos criativos, pendências) ligado ao
relatório da mineração.
