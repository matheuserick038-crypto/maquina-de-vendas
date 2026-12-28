# Etapa 5 — Criativos de vídeo

Objetivo: um lote de vídeos 9:16 prontos para o Gerenciador de Anúncios, com
voz que soa como gente, b-roll que combina com a fala e a mesma promessa da
página.

O motor é o kit em `SKILL/criativos/kit`. O passo a passo completo dele (pastas,
formatos, campos do lote, renderização) está em `SKILL/criativos/GUIA.md`.
**Leia o GUIA antes de escrever o primeiro lote.** Esta página diz o que muda
quando o criativo nasce dentro da máquina de vendas.

## 1. Card da etapa (uma chamada, 4 perguntas)

1. **Modo:** Criativos novos (Recomendado numa oferta nova) / Modelagem de um
   criativo que já escala / Variações de um validado do usuário.
   "Melhora esse validado e cria variações" = **Modelagem** (vídeos novos do
   zero com a estrutura dele). Só use "Variações" se o usuário pedir para manter
   o vídeo original.
2. **Quantidade:** 5 / 10 / 20 / 50.
3. **Legenda:** Variar entre os dois (Recomendado) / Caixa roxa / Palavra amarela.
4. **Voz:** veja a seção 3.

No modo autônomo (veja `SKILL.md`), pule este card: criativos novos, 4 ideias bem diferentes, legenda variada, voz
grátis.

## 2. De onde vem o roteiro

Nada de inventar do zero: o roteiro sai das etapas anteriores.
- **Promessa, preço e oferta:** do `maquina.json`. O preço falado no criativo é
  o mesmo da página.
- **Ganchos:** as cenas do dia a dia e as falsas soluções do avatar (etapa 2) e
  a seção "a cena do dia a dia" da página.
- **Ângulos e formatos:** os padrões anotados nas fichas da mineração
  ("gancho e formato dos criativos"), modelados, nunca copiados.
- **Objeções do FAQ** viram criativos no formato "pergunta frequente".

**Abra o produto antes de escrever.** Confira no próprio arquivo entregue ao comprador cada
promessa que vai para o roteiro (fases, séries, "sem equipamento", número de vídeos). Página e capa
também erram: num guia já à venda, as duas prometiam séries definidas que o PDF não trazia. O que não
estiver no produto sai do roteiro e precisa ser corrigido na página, senão vira reembolso.

**Preço na faixa.** Se o preço ajuda a vender, ponha na faixa fixa desde o primeiro quadro: a maioria
sai antes de ouvir o preço no fim da fala.

Varie os ângulos no lote (dor, curiosidade, teste, lista, objeção, preço,
demonstração). Nunca invente depoimento, cliente ou resultado.

## 3. Voz natural, sem cara de robô

A voz robótica derruba retenção. Regras para todo lote:

**Escolha da voz (card):**
- **ElevenLabs** (Recomendado se o usuário tiver conta): a mais natural. Chave em
  `~/.config/editar-criativo/.env`.
- **Voz grátis neural** (padrão sem ElevenLabs): use `pt-BR-ThalitaMultilingualNeural`
  ou `pt-BR-FranciscaNeural` (feminina) e `pt-BR-AntonioNeural` (masculina).
  Para Portugal, `pt-PT-RaquelNeural` / `pt-PT-DuarteNeural`.
  Velocidade entre `+0%` e `+8%`; acima disso soa apressado.
- **Narração própria** (o usuário grava): é a mais humana de todas. Os áudios vão
  para `05_audios/<id>.mp3` e o lote usa `"motor": "existente"`.

**Como escrever para a voz soar humana** (vale para qualquer motor):
- Escreva como se fala: "tá", "pra", "a gente", "olha só", "sabe aquela…".
- Frases curtas, de 6 a 14 palavras. Uma ideia por frase.
- Pontuação dá respiração: vírgula para pausa curta, ponto para pausa, "…"
  para suspense, "?" para entonação de pergunta. A legenda quebra em `. ? !`.
- Números como se fala: "quinze minutos", "sessenta e sete reais" quando o
  número for o centro da frase; "R$ 67" a voz às vezes lê errado — confira.
- Nada de lista lida em sequência ("primeiro, segundo, terceiro") sem pausa; use
  o formato "Lista numerada" do GUIA, com um corte por item.
- Sem siglas e sem palavra estrangeira que a voz pronuncia mal; troque ou
  escreva como se pronuncia.
- Alterne voz masculina e feminina entre os criativos do lote (`"voz"` no criativo).

**Confira o áudio antes de renderizar o lote todo:** narre 1 ou 2 criativos
(`python "$KIT/narrar.py" <lote> --ids c01,c02`), ouça/transcreva e ajuste o
texto onde a voz tropeçar. Depois renderize o resto.

## 4. B-roll: Pixabay

O kit busca vídeos e fotos grátis (uso comercial liberado) com
`buscar_midias.py`. Precisa da `PIXABAY_API_KEY`. Se faltar, siga o roteiro de
`etapas/00-preparacao.md` → "Pixabay": abrir `pixabay.com/api/docs/` no Chrome
do usuário, ele entra ou cria a conta, você lê a chave da página e grava no
`.env` sem mostrar.

- Termos **em inglês** e consistentes entre ofertas ("stretching", "back pain",
  "home office", "yoga mat") — a biblioteca local reaproveita downloads.
- 3 a 5 buscas cobrindo o que a narração mostra. Escolha as mídias de cada
  criativo à mão (`midias`, `midias_gancho`) em vez de deixar o sorteio.
- Imagens geradas na etapa 4 também servem como mídia (copie para `04_imagens`).
- Banco de imagem nunca simula depoimento.

## 5. Renderizar e conferir

Siga o GUIA (seções 5 a 7): lote em `07_roteiros/lote_NN.json`, `montar.py` em
segundo plano, conferir 2–3 quadros com o Read, entregar `01_prontos` + o CSV.

Grave em `maquina.json` → `criativos.lotes` o número do lote, a quantidade e os
ângulos.

### Conferir e entregar (aprendido na oferta Doce Calor, 14/12/2026)

- **"N vídeos com variações totalmente diferentes"** = N roteiros com gancho, cena de
  abertura, prova e voz diferentes, cada um com um ângulo do avatar. Não é o mesmo
  corpo com o gancho trocado.
- **Folha de quadros de cada vídeo antes de entregar** (≈17 quadros: gancho, cada
  troca de cena, oferta, chamada). Os erros que apareceram só assim: logo rosa
  sumindo sobre fundo rosa/vermelho na chamada final, texto que não cabe na largura,
  clipe que fica preto. Na chamada, use fundo escuro ou escureça o meio (vinheta).
- **Entrega abaixo de 30 MB por vídeo:** acima disso o arquivo não chega ao celular
  do usuário (só aparece no app do computador). Exporte com
  `libx264 -preset slow -crf 20 -maxrate 6M -bufsize 12M` + `loudnorm=I=-14:TP=-1.5:LRA=11`:
  30–38 s ficam entre 13 e 20 MB, sem perda visível (o Meta recomprime tudo).
- Meça o volume (`ebur128`): −14 LUFS ±0,5 e pico ≤ −1,3 dBFS. Diga ao usuário que
  o áudio foi medido, não ouvido.
- Mande cada vídeo assim que for aprovado, não o lote inteiro no fim.
