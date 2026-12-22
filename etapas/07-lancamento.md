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
- [ ] Preço e parcela iguais no vídeo, no texto do anúncio, na página e no checkout (abra e leia os quatro)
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

**Religar campanha antiga:** decida pela venda aprovada na UTMify (ou na plataforma), não pela compra que o Meta
mostra, que pode vir repetida. Receita menos gasto no período, por campanha. Deu prejuízo ou empatou, não religue
igual: troque os vídeos ou aumente o valor por cliente antes, e diga isso ao usuário com os números.

Não crie campanha por conta própria e não gaste dinheiro: publicar é com o usuário.

**Se o usuário pedir a campanha** (aprendido no Doce Calor, 15/12/2026), use o MCP da Meta:
- Pergunte a página e o Instagram; procure com `ads_get_user_pages` e `ads_get_ig_accounts`. Instagram que
  não aparece não está ligado à página/conta de anúncios: isso o usuário resolve no Gerenciador de Negócios.
- Conta de anúncios: a das ofertas novas mais recentes (`ads_get_ad_entities` nas contas, por data). Pixel:
  um por oferta (`ads_dataset_create`); confira os existentes com `ads_get_datasets` antes.
- A campanha nasce em **rascunho** (modo draft do MCP): nada roda até `ads_activate_entity`, que só o usuário
  autoriza. Orçamento nunca se inventa: pergunte o valor por dia.
- Vídeos: `ads_create_upload_url` por arquivo, POST dos bytes (Python `urllib`, fora do sandbox), depois
  `ads_finalize_upload`; o vídeo processa antes de virar criativo.
- Anúncio que entrega no Instagram precisa do `instagram_user_id` no criativo, e criativo não muda depois:
  só crie os anúncios quando o Instagram certo estiver ligado.
- Erro "Ad Account Has No Access To Instagram Account" (1815199): o Instagram aparecer em
  `ads_get_ig_accounts` não basta. Veja o dono em `ads_get_ad_accounts` (business da conta) e no Gerenciador
  de Negócios (Contas do Instagram → "Propriedade de"). Se forem portfólios diferentes: no portfólio dono,
  Instagram → Atribuir parceiro → ID do portfólio da conta → chave Anúncios → Atribuir; depois, no portfólio
  da conta, Instagram → Conectar ativos → Outros ativos → marcar a conta de anúncios → Adicionar.
  Pelo agent-desktop, chaves e alguns botões dessas janelas não respondem ou saem "ambíguos": deixe esses
  cliques para o usuário e faça o resto. Cuidado: `find --name "Adicionar"` também pega a estrela de
  favoritos do Chrome; procure o botão dentro de `window:<título da janela>`.
- **Não tire o Instagram do portfólio dono para mudá-lo de portfólio ou de página.** Caso Doce Calor
  (15/12/2026): o Instagram saiu do portfólio dono para entrar no da página certa. Daí em diante a Meta deu
  só "Ocorreu um erro" pela página, pelo Gerenciador e pelo app do Instagram, e o Instagram perdeu o acesso
  à conta de anúncios. Para os anúncios basta o parceiro + Conectar ativos acima; a página ligada ao perfil
  não muda quem aparece no anúncio. Se precisar mesmo trocar a página, faça pelo app do Instagram (Editar
  perfil → Página) **antes** de mexer em portfólio, e se der erro, espere um dia em vez de insistir.
  No app, "Conectar ao Facebook" não deixa a conta de anúncios vazia: escolha uma conta do próprio
  portfólio, nunca uma conta pessoal (ela pode ir para o portfólio sem volta).
- Depois de liberar, o rascunho continua mostrando o erro antigo: qualquer edição no anúncio (ex.: nome)
  revalida e o erro some.
- **Repaginar uma página do Facebook que já existe** (caso Doce Calor, 17/12/2026: a página "Sindico Digital"
  virou "Doce Calor"). Página nova não tem histórico; reaproveitar uma parada é mais rápido. Peça o sim do
  usuário (o nome antigo some, e apagar foto não tem volta) e o OK para o modo `--headed`: os menus do
  Facebook (foto do perfil, capa, lápis das fotos, categoria) não abrem pela árvore de acessibilidade, só
  com `mouse-click --headed --xy`. Na janela do Chrome maximizada, a coordenada do screenshot é a da tela.
  - Nome: `facebook.com/settings/?tab=profile` → Nome → Editar → `set-value` no campo → "Conferir
    alteração". A Meta pede a **senha da conta**: essa parte é do usuário. Saiu aprovado na hora, mas
    depois o nome fica travado 60 dias.
  - Bio, categoria e link: aba Sobre. Em campo de texto, clique no campo e use `set-value` com o ref novo
    (`type --headed` às vezes não registra). Na categoria, um `type --headed` só com o começo da palavra,
    depois clique na sugestão: ctrl+a + type embaralha o texto.
  - Capa ("Editar foto da capa" → Carregar foto) e perfil (clique na foto → Escolher foto do perfil →
    Carregar foto) abrem a janela "Abrir" do Windows: `set-value` no campo `Nome:` com o caminho completo,
    `press --headed return`, depois "Salvar alterações" ou "Salvar".
  - Fotos antigas: aba Fotos → lápis da foto → Excluir foto → Excluir. Troque perfil e capa **antes**:
    a foto atual não sai. Apagar a foto apaga também o post dela.
  - Arte de perfil (1080x1080) e capa (1640x624) saem por um script na pasta da página, com as fontes e cores
    do site (no Doce Calor, `pagina/_src/pagina_facebook.py`). Na capa, o texto fica no meio: o Facebook
    corta as bordas, e a foto de perfil cobre o canto de baixo à esquerda.
- Na página: pixel com PageView, `InitiateCheckout` no clique do botão e as UTMs/`fbclid` da URL copiadas
  para o link do checkout. Confira no navegador com `?utm_source=teste`.

## 5. Encerrar

Atualize o `maquina.json` (`etapa_atual: 7`, `pendencias` com o que ficou com o
usuário). Se houver cofre do Obsidian, salve um resumo da oferta (produto,
preço, links da página e do checkout, pasta dos criativos, pendências) ligado ao
relatório da mineração.
