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
  liberar módulos na área de membros.
- **Só no painel:** enviar imagens e vídeos (capa do produto, imagem do order
  bump, vídeo de aula), reembolso, saque, afiliados.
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

## 4. Trazer o checkout para a página

Pegue o link do checkout criado e:
1. Coloque no lugar único do link (`CHECKOUT_URL` / `PRECOS.checkout`).
2. Confira preço e parcela da página contra o checkout.
3. Republique (etapa 3, passo 5) com o sim do usuário.
4. Abra a página publicada e clique num botão de compra para confirmar que leva
   ao checkout certo — só abrir, sem preencher nada.

Grave `plataforma.nome`, `produto_id` e `checkout_url` no `maquina.json`.
