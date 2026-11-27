# Máquina de vendas

![Máquina de vendas: da mineração ao foguete](exemplos/banner.jpg)

**Uma skill do [Claude Code](https://claude.com/claude-code) que monta uma
oferta low ticket inteira com você — da pesquisa do mercado até deixar tudo
pronto para subir a campanha no Meta Ads.**

Você diz algo como *"quero montar uma oferta de receitas de pão para o
Brasil"*. O Claude conduz o resto em etapas: pesquisa o que já está vendendo,
ajuda a decidir o produto e o preço, escreve e publica a página de vendas, gera
as imagens, produz os vídeos dos anúncios e cadastra o produto na plataforma de
pagamento. A cada etapa ele mostra o que fez e te pergunta, em cards de
múltipla escolha, como seguir.

---

## Como funciona

```mermaid
flowchart LR
    A[0 · Preparação] --> B[1 · Mineração]
    B --> C[2 · Oferta e avatar]
    C --> D[3 · Página de vendas]
    D --> E[4 · Imagens]
    E --> F[5 · Criativos]
    F --> G[6 · Plataforma]
    G --> H[7 · Lançamento]
```

Cada etapa usa o que a anterior produziu: a página precisa do preço, o criativo
precisa da promessa da página, o cadastro na plataforma precisa dos dois. Você
pode começar de qualquer ponto (por exemplo, "já tenho o produto, faz a página")
e pular o que já tem.

| Etapa | O que você faz | O que o Claude faz | O que sai |
|---|---|---|---|
| **0. Preparação** | responde se tem conta no Pixabay e ElevenLabs | confere Python, ffmpeg, Node, Vercel e agent-desktop; cria a pasta da oferta; lê a chave do Pixabay no seu Chrome e grava sem mostrar (o login é seu) | ferramentas prontas, pasta da oferta |
| **1. Mineração** | escolhe mercado e nicho | lê a Biblioteca de Anúncios da Meta com buscas de infoproduto, descarta quem vende por WhatsApp/Direct (sem X1), conta anúncios ativos e dias no ar de cada oferta, lê preço, parcela, bônus e garantia na página de cada uma | ranking das ofertas que parecem escaladas, com link direto e preço completo |
| **2. Oferta e avatar** | escolhe o que modelar e a estratégia de preço | compara as melhores ofertas, sugere preço (o do mercado, um de entrada, ou testar os dois), monta o avatar, a promessa e o "por que nada funcionou antes" | o produto, o preço, o público e a promessa, por escrito |
| **3. Página de vendas** | escolhe uma entre 2–3 direções visuais | lê o produto e o público, propõe direções visuais próprias, escolhe os blocos de conversão que servem àquele produto, escreve, testa no celular e publica num endereço novo | página no ar, sem rastreamento, com o preço certo |
| **4. Imagens** | já estar logado no ChatGPT | abre o ChatGPT no seu Chrome pelo agent-desktop, escreve cada pedido, espera a imagem, clica em "Copiar imagem" e salva otimizada no site (nada vai para Downloads) | fotos leves com a cara da página |
| **5. Criativos** | escolhe modo, quantidade, legenda e voz | escreve roteiros a partir da oferta e da mineração, narra com voz natural, busca b-roll no Pixabay e monta os vídeos | vídeos 9:16 prontos + planilha para nomear os anúncios |
| **6. Plataforma** | escolhe Ticto, Cakto ou Hotmart e autoriza a conexão | cria produto, oferta, checkout, cupom e área de membros onde a plataforma permite, e diz o que só dá pelo painel | produto vendável e o link do checkout na página |
| **7. Lançamento** | passa o ID do pixel quando quiser | instala pixel e UTM, confere tudo e propõe a primeira campanha | checklist final; você sobe a campanha |

O progresso fica salvo num `maquina.json` dentro da pasta da oferta. Dá para
parar e, outro dia, dizer *"continua a oferta do pão"*.

---

## Exemplos de criativos

Três vídeos gerados pela etapa 5 para uma **oferta fictícia** ("Pão Caseiro sem
Sova", R$ 19,90), só com vídeos do Pixabay e voz neural grátis. Saíram do kit
sem nenhuma edição manual. O roteiro completo está em
[`exemplos/lote_exemplo.json`](exemplos/lote_exemplo.json).

| Curiosidade + faixa de preço | Lista de erros | Pergunta frequente |
|:---:|:---:|:---:|
| <img src="exemplos/e01.gif" width="200"> | <img src="exemplos/e02.gif" width="200"> | <img src="exemplos/e03.gif" width="200"> |
| [▶ vídeo com som](exemplos/e01.mp4) | [▶ vídeo com som](exemplos/e02.mp4) | [▶ vídeo com som](exemplos/e03.mp4) |
| Gancho "esse pão não foi sovado nem um minuto", faixa com nome e preço depois do gancho, legenda em palavra amarela, voz feminina. | "Erro 1, 2, 3" entra na palavra falada, cada erro com suas imagens, legenda em caixa roxa, voz masculina. | Cartão branco com a objeção, respondida na sequência, legenda em palavra amarela. |

Os GIFs mostram os 6 primeiros segundos, sem som. Os vídeos têm de 25 a 30 s.

![Quadros dos três exemplos](exemplos/galeria.jpg)

---

## Princípios embutidos

- **Só site direto.** Oferta que vende no um a um (WhatsApp, Direct, bot) não
  entra na mineração nem vira modelo.
- **Modelar, não copiar.** Do concorrente se aproveita o padrão — ângulo,
  estrutura da oferta, formato do criativo, faixa de preço. Texto, vídeo e
  imagem dele nunca entram.
- **Cada página tem a cara do produto.** Não existe página modelo. O que se
  repete são os blocos de conversão (as perguntas que a página responde); o
  visual, a ordem e a forma dos blocos são criados para cada oferta.
- **Voz que soa como gente.** Roteiro escrito como se fala, frases curtas,
  pausas pela pontuação, e um teste de 1–2 narrações antes do lote inteiro.
- **Nada de prova falsa.** Sem depoimento, cliente, número de alunos ou
  notificação de compra inventados. Sem promessa de cura em anúncio de saúde.
- **Sem rastreamento até o fim.** A página nasce sem pixel e sem UTM; entram na
  etapa 7, com os seus IDs.

## Segurança das suas contas

- Senha e código de verificação, **só você digita**. O Claude abre a tela e espera.
- O Claude opera o seu Chrome numa **aba** do navegador que já está aberto (nunca abre outra janela ou sessão) e, no ChatGPT, usa **uma conversa só** por oferta, com pausas entre os pedidos, para não parecer robô. Ele nunca fecha o Chrome inteiro.
- Criar conta, gerar chave, conectar plataforma e publicar página: **sempre com o
  seu sim**, uma ação por vez.
- Chaves de API ficam em `~/.config/editar-criativo/.env`, nunca no chat.
- O Claude **não compra, não paga e não sobe campanha**. Compra de teste e
  campanha são com você.

## Plataformas de pagamento

Levantado nas páginas oficiais em novembro de 2026 (elas mudam; a skill pede
para conferir antes):

| | Conexão | Cria pelo MCP | Fica no painel |
|---|---|---|---|
| **Ticto** | autorização na conta (OAuth), só o dono do time | produto, oferta, checkout com order bump, cupom, turmas e módulos da área de membros | upload de capa, imagens e vídeos de aula |
| **Cakto** | `https://mcp.cakto.com.br` com login (ou chave) | produto, ofertas, área de membros pela API, com prévia antes de cada escrita | o que a API não cobrir (a skill verifica) |
| **Hotmart** | credencial pessoal na extensão do Claude Desktop | cupons, consultas, assinaturas, reembolsos | produto, checkout e área de membros |

---

## Instalar

```powershell
git clone https://github.com/matheuserick038-crypto/maquina-de-vendas "$env:USERPROFILE\.claude\skills\maquina-de-vendas"
python -m pip install edge-tts pillow
```

Você vai precisar de:
- **Python 3.10+** e **ffmpeg** — para os vídeos (`winget install Gyan.FFmpeg`);
- **Node** e a **[Vercel CLI](https://vercel.com/docs/cli)** — para publicar a
  página (`npm i -g vercel`);
- o **[agent-desktop](https://github.com/vercel-labs/agent-desktop)** (Vercel
  Labs) — é com ele que o Claude usa o ChatGPT, o Pixabay e o painel da
  plataforma no **seu** Chrome, onde você já está logado. Sem extensão de
  navegador: ele opera o Chrome pela acessibilidade do sistema, sem tomar o seu mouse na maior parte do tempo. Instale com
  `npm install -g agent-desktop --allow-scripts=agent-desktop`;
- o **app do Claude para desktop** — o navegador que vem nele lê a Biblioteca
  de Anúncios e testa a página;
- uma conta grátis no **[Pixabay](https://pixabay.com/api/docs/)** (a skill pega a chave com você).

Depois é só pedir no Claude Code: *"máquina de vendas para um produto de
<nicho> no Brasil"*, ou digitar `/maquina-de-vendas`.

## O que tem aqui dentro

```
SKILL.md                    o mapa: etapas, cards de perguntas, regras e segurança
etapas/00..07-*.md          passo a passo de cada etapa (lido só quando chega nela)
referencias/                blocos de conversão e direção de arte por produto
mineracao/                  scripts que leem a Biblioteca de Anúncios + guia de buscas
scripts/                    gerar imagens no ChatGPT e pegar a chave do Pixabay pelo agent-desktop, otimizar imagens
criativos/                  kit de vídeo (Python + ffmpeg) e o GUIA de uso
exemplos/                   os três criativos acima, o banner e os créditos
```

## Créditos

- Kit de criativos: da skill [editar-criativo](https://github.com/matheuserick038-crypto/editar-criativo).
- Vídeos dos exemplos: [Pixabay](https://pixabay.com/), licença do Pixabay;
  autores em [`exemplos/creditos-pixabay.csv`](exemplos/creditos-pixabay.csv).
- Banner: gerado no ChatGPT pela própria etapa 4 da skill.
