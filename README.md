# Máquina de vendas

Skill do [Claude Code](https://claude.com/claude-code) que monta uma oferta low
ticket **do zero até ficar pronta para subir campanha** no Meta Ads, em etapas,
fazendo as perguntas em cards ao longo do caminho.

```
0 Preparação → 1 Mineração → 2 Oferta e avatar → 3 Página de vendas
→ 4 Imagens (ChatGPT) → 5 Criativos de vídeo → 6 Plataforma → 7 Lançamento
```

| Etapa | O que o Claude faz |
|---|---|
| 0. Preparação | Checa Python, ffmpeg, Node, Vercel; cria a pasta da oferta; pega a chave do Pixabay pelo seu navegador (você faz o login) |
| 1. Mineração | Lê a Biblioteca de Anúncios da Meta, descarta X1 (WhatsApp, Direct, bot), conta anúncios ativos e dias no ar por domínio, lê preço e valores de cada página |
| 2. Oferta e avatar | Escolhe com você o que modelar, o preço (mercado, entrada ou teste A/B), o avatar, a promessa e o mecanismo |
| 3. Página de vendas | Lê o produto, o público e o nível de consciência, propõe 2–3 direções visuais próprias para ele e monta a página com os blocos de conversão que servem àquele produto — sem página modelo, cada oferta sai com a sua cara. Preço numa fonte só, sem rastreamento, testada no celular e publicada num projeto novo da Vercel |
| 4. Imagens | Gera as fotos da página no ChatGPT em que você está logado, baixa, otimiza e coloca no site |
| 5. Criativos | Vídeos 9:16 em lote: roteiro a partir da oferta, voz natural (ElevenLabs, voz neural ou a sua), b-roll do Pixabay, legenda palavra a palavra, faixas, efeitos |
| 6. Plataforma | Conecta o MCP da Ticto, Cakto ou Hotmart (você autoriza) e cria produto, oferta, checkout, cupom e área de membros onde a plataforma permite |
| 7. Lançamento | Coloca o checkout e o pixel na página, checklist final e sugestão da primeira campanha |

Cada etapa termina com um resumo e um card para seguir, pular ou parar. O
progresso fica em `maquina.json` na pasta da oferta, então dá para retomar
depois ("continua a oferta X").

## Instalar

```powershell
git clone https://github.com/matheuserick038-crypto/maquina-de-vendas "$env:USERPROFILE\.claude\skills\maquina-de-vendas"
python -m pip install edge-tts pillow
```

Precisa de Python 3.10+ e ffmpeg (criativos). Para a página: Node e a
[Vercel CLI](https://vercel.com/docs/cli) (`npm i -g vercel`). Para imagens e
contas: a extensão **Claude in Chrome** ligada ao seu navegador.

Depois é só pedir no Claude Code: *"máquina de vendas para um produto de
<nicho> no Brasil"* ou `/maquina-de-vendas`.

## Estrutura

```
SKILL.md                  o mapa: etapas, cards, regras e segurança
etapas/00..07-*.md        passo a passo de cada etapa (lidos só quando chega nela)
mineracao/                scripts da Biblioteca de Anúncios + guia de buscas
referencias/              blocos de conversão (funções, formas, ordem) e direção de arte por produto
scripts/                  baixar imagens do ChatGPT, otimizar e conferir
criativos/                kit de vídeo (adaptado de editar-criativo) + GUIA.md
```

## Regras embutidas

- Só site direto: oferta que vende por WhatsApp/Direct fica de fora.
- Modelar, não copiar: do concorrente se usa o padrão, nunca texto, vídeo ou imagem.
- Nada de promessa de cura em anúncio de saúde, nada de depoimento ou
  notificação de compra inventados.
- Página nasce sem pixel e sem UTM; rastreamento entra só no fim, com seus IDs.
- Senhas e códigos, só você digita. Chaves ficam em
  `~/.config/editar-criativo/.env`, nunca no chat. Criar conta, gerar chave,
  conectar plataforma e publicar: sempre com o seu sim.
- O Claude não compra, não paga e não sobe campanha.

## Créditos

O kit de criativos vem da skill
[editar-criativo](https://github.com/matheuserick038-crypto/editar-criativo).
As informações dos MCPs da Ticto, Cakto e Hotmart foram levantadas nas páginas
oficiais em novembro de 2026; confira a página de ajuda de cada plataforma,
porque elas mudam.
