# Etapa 6 — Plataforma: produto, checkout e área de membros

Objetivo: deixar o produto cadastrado e vendável — produto, oferta com o preço
da página, checkout (com order bump, se houver), cupom se o usuário quiser, e a
área de membros com o entregável — e trazer o **link do checkout** para a página.

Informação levantada em nov/2026 nas páginas oficiais. Plataforma muda: antes
de usar, confira a página de ajuda dela e diga ao usuário se algo mudou.

## 1. Card da etapa

1. "Em qual plataforma o produto vai ficar?" — Ticto / Cakto / Hotmart /
   Outra ou nenhuma (o usuário cadastra sozinho; você só prepara o material)
2. "O que eu crio por você?" (multiSelect) — Produto + oferta + checkout
   (Recomendado) / Área de membros com o entregável / Cupom de desconto /
   Order bump no checkout

## 2. Conectar o MCP (com o sim do usuário)

Conectar dá a você acesso de escrita à conta de vendas dele. Diga o que vai ser
liberado e peça o sim antes. Quem conecta e autoriza é ele.

### Ticto — a mais completa para esta etapa
- **Conexão:** OAuth, sem chave. Só o **dono do time** conecta. No painel da
  Ticto: menu do avatar → **MCP** → **Dados de conexão** → "Copiar endpoint".
  Ele cola o endereço aqui (não é segredo) e você roda:
  `claude mcp add --transport http ticto <endereço>`
  Depois ele digita `/mcp`, escolhe **ticto** → **Authenticate**, e marca as
  áreas na tela "Autorizar acesso". Peça para liberar **Produtos** e **Área de
  membros** (e Pedidos/Relatórios se quiser acompanhar vendas).
- **Faz pelo MCP:** criar produto (digital), criar oferta ("oferta de R$ 67 à
  vista"), criar checkout e configurar order bump, criar cupom, criar turma e
  liberar módulos na área de membros. Desde dez/2026 também **sobe arquivos**:
  `upload_product_media` (capa), `upload_member_media` (capas, PDF de aula),
  `upload_checkout_media` (banner, imagem do bump). Veja "Order bump e arquivos
  na Ticto" abaixo.
- **Só no painel:** vídeo de aula (vai por URL do provedor), reembolso, saque,
  afiliados.
- **Cuidados:** valores em centavos; exclusões começam desmarcadas e pedem
  confirmação; conexão vence após 14 dias sem uso. Pode aparecer o aviso "Este
  aplicativo não foi verificado" — é esperado.

### Cakto
- **Conexão:** `claude mcp add --transport http cakto https://mcp.cakto.com.br`
  (não confunda com `app.cakto.com.br/mcp`). Depois `/mcp` → **cakto** →
  **Authenticate**: login na Cakto com código por e-mail; para criar coisas ele
  precisa escolher **"Autorizar com alterações"** (não "Só leitura").
  Alternativa por chave (Integrações → Cakto MCP); o segredo aparece uma vez e
  é senha — não peça para colar no chat.
- **Faz pelo MCP:** `cakto_whoami` (conta e escopos), busca na documentação da
  API e `cakto_call`, que executa operações da API pública — a própria Cakto
  cita criar produto, ofertas e área de membros. Antes de cada criação, use
  `cakto_search_api`/`cakto_get_endpoint` para achar a operação certa.
- **Cuidado importante:** escrita sem `confirm: true` devolve uma prévia. Sempre
  chame **primeiro sem** `confirm`, mostre a prévia ao usuário, e só repita com
  `confirm: true` depois do sim dele. A Cakto avisa que mandar `confirm: true`
  de primeira executa direto.
- Cupom, order bump e envio de capa não estão confirmados na documentação lida;
  verifique com `cakto_search_api` e, se não houver, deixe para o painel.

### Hotmart
- **Conexão:** credencial pessoal criada no painel (Ferramentas → Credenciais
  Hotmart → Criar credencial → Hotmart MCP), usada na extensão da Hotmart no
  Claude Desktop (Connectors). Não há comando oficial de Claude Code publicado.
- **Faz pelo MCP:** consultar vendas, produtos, assinaturas, alunos; criar e
  excluir cupom, cancelar/reativar assinatura, reembolso — com confirmação.
- **Não faz pelo MCP:** criar produto, oferta, checkout, área de membros. Isso
  fica no painel (a Hotmart tem o Launchpad, ferramenta própria de IA, para
  página e área de membros). Na Hotmart, prepare o material e guie o usuário no
  painel, passo a passo.
- **Área de membros de eBook pelo navegador (testado em 26/12/2026).** A Hotmart cria
  a área sozinha com o produto; falta só a aparência, em Área de Membros →
  Personalizar. Dá para fazer com o Claude no Chrome já logado.
  - Tamanhos: vitrine 1920x640; login 1920x640 (1920x1080 também serviu); banner do produto 1920x640
    (até 5 MB); capa vertical 720x1040; capa horizontal 1280x720; logo PNG
    transparente nas versões escura e clara.
  - No banner do produto, título fica à esquerda e a capinha cobre a faixa de 60% a
    77% da largura. Ponha a pessoa da foto depois de 80%, sem texto na arte.
  - Banner do produto: o envio abre a janela "Processando imagem". Espere uns 10 s até ela
    fechar sozinha; clicar em Publicar antes cancela sem avisar.
  - Vitrine: depois de enviar o banner, volte para a lista (seta) e só então
    Publicar. Publicar dentro do formulário diz "sucesso", mas não salva.
  - Espere o aviso verde antes de trocar de página, e recarregue para conferir.
  - Capas grandes na entrada: Vitrine → Seções → Criar seção → Produtos → Vertical, título no
    idioma do comprador, e Publicar ali mesmo (voltar antes perde tudo). Depois oculte
    "Minhas compras", que vira lista repetida. Cada aluno vê só o que comprou.
  - No banner da vitrine, Publicar ainda mostra "Carregando o arquivo". Espere uns 15 s: sair
    antes perde a imagem.
  - No celular a Hotmart corta uns 90 px de cada lado do banner da vitrine: comece o texto a
    180 px da borda. A página pública demora alguns minutos para trocar a imagem; o painel
    recarregado mostra se salvou.
  - **A foto mostra o que o produto ensina.** Produto de mobilidade pede alongamento, rotação e
    equilíbrio, nunca halter ou barra: o usuário reprovou capas com peso porque não tinham a ver
    com o produto (27/12/2026). Use uma pose diferente em cada plano.
  - Foto de fundo preto: recorte a pessoa (rembg + isnet, o `recortar.py` da skill editar-criativo)
    e ponha na frente de um círculo claro. Clareie a cópia que vai para o recorte (gama 0,45), senão
    a roupa preta se perde no fundo. Sem recorte, deixe o centro do círculo escuro.
  - Arquivo enviado não pode ser renomeado: use nome limpo, no idioma do comprador.
- **Pixel da Meta no produto (testado em 26/12/2026).** Ferramentas → Pixel de
  rastreamento → facebook + Instagram, um produto por vez. Marque "Vendas
  realizadas" e "Visitas na Página de pagamento", com envio via WEB.
  - "Diferenciar pagamento imediato e não imediato" só salva com a API de Conversão, que
    pede token: o usuário gera e cola. É a melhor opção quando há boleto ou OXXO.
  - Sem token, use "Apenas pagamentos imediatos", para boleto não pago não contar como
    venda. Avise que boleto pago depois não aparece na Meta.
  - Teste abrindo o checkout em Chrome limpo: o bloqueador de anúncios esconde o pixel.
- Há servidores MCP de terceiros para a API da Hotmart. Não instale nenhum sem o
  usuário pedir: eles recebem credenciais com acesso amplo à conta.

## 3. O que criar, na ordem

Use os dados do `maquina.json` (nome, descrição, preço, parcelas, bump,
entregáveis). Mostre o que vai criar antes de cada escrita e espere o sim.

1. **Produto:** nome, descrição curta (a promessa da página, sem promessa de
   cura), tipo digital, garantia de 7 dias.
2. **Oferta:** preço à vista igual ao da página. Confira o parcelamento que a
   plataforma calcula e, se a parcela for diferente da página, **atualize a
   página** (a plataforma é a verdade).
3. **Checkout:** a oferta principal; order bump se houver (produto barato e
   complementar, R$ 9,90–19,90). Campos do formulário: só o necessário.
4. **Cupom** (se pedido).
5. **Área de membros:** curso com módulos na ordem do método (Fase 1, Fase 2,
   Fase 3, Bônus). Aulas e PDFs: o MCP cria a estrutura; **upload de arquivo e
   vídeo é no painel** (Ticto e, em geral, as outras).
6. **Capa e imagens do produto:** use as imagens da etapa 4 (ou uma capa do
   produto). Upload também é pelo painel.

### O que só dá pelo painel: você faz pelo agent-desktop

Upload de capa, imagem do order bump, PDFs e vídeos de aula, e (na Hotmart)
criar produto e checkout: abra o painel da plataforma numa aba (não janela nova) do
Chrome do usuário (`abrir_no_chrome` de `chatgpt_imagem.py`) e opere com o
agent-desktop (`find` → `click`/`set-value` → conferir), como no ChatGPT.

- O usuário precisa estar logado no painel. Se cair na tela de login, ele entra.
- **Escolher arquivo** abre a janela do Windows "Abrir": ela é outra janela
  (`agent-desktop list-windows`), com um campo "Nome do arquivo" onde você faz
  `set-value` com o caminho completo e clica em "Abrir". Se o campo não aceitar
  sem `--headed`, peça ao usuário para liberar o modo com mouse e teclado
  (`--headed`) só para esse passo.
- Antes de cada coisa que muda a conta (salvar produto, publicar oferta, enviar
  arquivo para a área de membros), diga o que vai fazer e espere o sim.
- Feche a janela do painel ao terminar.

Teste de compra é do usuário. Você não compra, não paga e não preenche cartão.

### Order bump e arquivos na Ticto (aprendido na oferta Doce Calor, 14/12/2026)

- **A lista `bumps` vai inteira.** `get_checkout` → acrescente/edite → `update_checkout`
  com `confirm: true` (depois do sim). Imagem já gravada volta com a URL de
  `assets.ticto.cloud` que veio no `get_checkout`; imagem nova vai por `media_key`.
- **`media_key` é de uso único.** Para pôr a mesma imagem nos checkouts Básico e
  Completo, faça dois `upload_checkout_media` (kind `bump_image`).
- **Cores do bump:** `border` é a cor da faixa do título; `title` é a cor do texto
  **dentro dessa faixa**. Faixa escura pede `title: "#FFFFFF"`. Com as duas iguais
  (ex.: `#C2365E` e `#C2365E`) o título some no celular — erro real que o usuário viu.
- **Imagem do bump:** máximo 320 × 320 e a Ticto decide o tamanho na tela (pequeno).
  Capa de livro com letra miúda não se lê. Faça uma imagem própria: foto recortada
  de perto, nome do bump em 2 palavras grandes (≈ 46 px a 320 px), selo curto
  ("40 receitas", "6 kits"). Renderize a 640 px e reduza para 320 (Chrome headless).
- **Descrição do bump:** uma frase de até ~100 caracteres com o número e o ganho.
  Parágrafo longo empurra o checkbox para baixo no celular.
- **Arquivo acima de 700 KB** (PDF de aula, imagem) só sobe por URL pública:
  1. melhor: o link de download que o Canva devolve no `export-design` (público,
     vale ~1 dia, não publica nada novo);
  2. senão, hospedar por minutos num projeto Vercel à parte e apagar depois
     (`vercel project rm`) — isso publica o arquivo: **peça o sim antes**; o modo
     automático bloqueia o deploy sem ele.
  Até 700 KB dá por `base64`, mas custa muito texto: prefira URL.
- **Pixel da Meta na Ticto só pelo painel** (dez/2026 o MCP não tem campo de pixel): TICTOOLS → PIXEL DE
  RASTREAMENTO → card FACEBOOK → + ADICIONAR → produto + ID do pixel → (opcional, recomendado) "Usar API de
  Conversões" com o token gerado no Gerenciador de Eventos → eventos → Salvar. O token é segredo: quem cola é o
  usuário. Passe esse roteiro para ele fazer: pelo agent-desktop o menu lateral do painel só tem ícones sem
  nome, a linha do produto não é clicável, e endereços adivinhados (`/products/<id>/edit`, `/tictools/pixels`)
  abrem em branco. Se o pixel tiver lista de domínios permitidos, inclua `ticto.app` e `ticto.io`.
- **O MCP não cria área de membros (portal), só edita** (dez/2026). Peça logo no começo para o usuário criar o
  portal vazio no painel, só com nome, descrição e subdomínio: dá para fazer pelo celular. Curso só aceita oferta
  com portal vinculado e turma, então sem isso o checkout também para. Enquanto espera, crie pelo MCP
  produtos (`is_active: false`), conteúdos, módulos, aulas e arquivos.
  Com o Chrome do usuário já logado, dá para criar por ele: `/members-area/portals` pode travar em "ticto";
  clique no ícone Área de Membros do menu → Criar Portal. Troque os limites de comentário (vêm 0 e 1000, fora da
  regra: use 30 e 500). Arte e cor entram depois, por `update_member_portal`.
- **`create_offer_advanced` na cobrança única** (dez/2026): `currency_id: 1` (não "BRL"), mande
  `allow_bank_slip_installments: false` e não mande `is_subscription`. Teste uma oferta antes de criar as outras.
  A oferta nasce com `transfer_fixed_fee_to_buyer: true`: confira o total no checkout contra o preço do anúncio.
- **A Ticto pede a página pública** (`sales_page_url`) para criar o produto. Publique antes, com `noindex` e o botão
  de compra sem link.
- **Anexo novo no CDN da Ticto pode dar 403 de fora** (`mozart-cdn.ticto.cloud`)
  por um tempo, enquanto o antigo abre. Não é erro do upload: peça ao usuário para
  abrir a aula logado na área de membros.

- **Nome e descrição travam depois da aprovação** (28/12/2026): a API só aceita mudar em rascunho ou correção
  pendente, e a aprovação sai em minutos. Feche o tamanho do produto (temas, séries, quantidade) **antes** de
  criar; no nome do produto não ponha número nem série que possa crescer. Capa, checkout, bumps e aulas mudam.
- **Trocar anexo de aula:** em `update_member_lesson`, a chave nova vai em `contents.url` com `type: "s3"`.
  Mandar em `contents.media_key` responde sucesso e mantém o arquivo antigo: confira se a `url` devolvida mudou.
- **Limite de ritmo:** até umas 7 gravações seguidas; depois vem `retry_after` e nada é gravado. Repita só as negadas.
- **Produto cresceu?** Refaça também capas, banners, selos dos bumps, textos das aulas, descrição do portal e a
  fala dos vídeos: a quantidade antiga costuma ficar escondida neles.

### Imagem com link (PDF clicável para entregar no bump)

Para um arquivo onde tocar na imagem abre uma ferramenta/página:
1. Monte a arte (HTML → PNG no Chrome headless), suba no Canva
   (`create-upload-url` + POST dos bytes) e crie o design com ela (`create-design`
   com `references`). O Canva recria a arte com elementos editáveis: confira a
   miniatura (ele duplicou uma seta e colou dois textos).
2. Link no Canva só existe em **texto** (`format_text` → `link`). Ponha no botão
   e no título, `commit`, e exporte em PDF: os links vêm junto.
3. Para a **página inteira** ficar clicável, rode
   `python SKILL/scripts/pdf_link.py entrada.pdf saida.pdf <url>`: acrescenta um
   link do tamanho da página e comprime as imagens.
   Não converta as imagens do Canva para RGB com o Pillow: elas têm a
   transparência numa máscara separada (`/SMask`) e aparecem caixas pretas.
   O script recomprime só a cor e mantém a máscara.
4. Confira os links com `pymupdf` (`page.get_links()`) antes de subir.

## 4. Trazer o checkout para a página

Pegue o link do checkout criado e:
1. Coloque no lugar único do link (`CHECKOUT_URL` / `PRECOS.checkout`).
2. Confira preço e parcela da página contra o checkout.
3. Republique (etapa 3, passo 5) com o sim do usuário.
4. Abra a página publicada e clique num botão de compra para confirmar que leva
   ao checkout certo — só abrir, sem preencher nada.

Grave `plataforma.nome`, `produto_id` e `checkout_url` no `maquina.json`.
