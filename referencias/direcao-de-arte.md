# Direção de arte por produto

Cada página tem a cara do **seu** produto, do **seu** público e do **seu**
mercado. O que se repete entre páginas são os princípios de conversão (veja
`blocos-de-conversao.md`), nunca o visual. Duas páginas feitas por esta skill
não podem parecer a mesma página com outras palavras.

## 1. Ler o produto antes de desenhar

Responda por escrito, em 6 linhas, antes de escolher qualquer cor:

1. **Quem compra** (idade, gênero predominante, classe, momento de vida) e
   **onde ele está** quando vê o anúncio (celular à noite, intervalo do trabalho).
2. **A emoção da compra:** alívio (dor, cansaço), desejo (beleza, status),
   segurança (dinheiro, saúde dos filhos), curiosidade, pertencimento.
3. **O nível de consciência:** já sabe que tem o problema? Já conhece soluções?
   Já viu muitas ofertas iguais? (Muito consciente → oferta e prova na frente.
   Pouco consciente → história e cena antes da oferta.)
4. **O que o produto já tem de visual:** capa do e-book, logo, cores do criador,
   fotos reais, vídeo do especialista. A página nasce disso, não ao contrário.
5. **O que os concorrentes escalados fazem visualmente** (da mineração): o padrão
   do nicho. Decida o que manter (o público espera) e onde se diferenciar.
6. **Mercado e idioma:** Brasil, Portugal, Espanha, Chile mudam vocabulário,
   moeda e às vezes a estética (Portugal tende a mais sóbrio que o Brasil).

## 2. Propor 2 ou 3 direções (card)

Com essas respostas, monte 2 ou 3 direções **realmente diferentes** e mostre ao
usuário num card (`AskUserQuestion` com `preview` em cada opção, descrevendo a
direção em texto: paleta com hex, fontes, clima, como fica o hero). Exemplo de
três direções para o mesmo produto:

| Direção | Paleta | Tipografia | Clima | Hero |
|---|---|---|---|---|
| Clínica e confiável | branco, azul-petróleo, cinza quente | serifada moderna + sans limpa | consultório bem cuidado | foto do especialista + selo de método |
| Caseira e acolhedora | creme, terracota, verde-oliva | sans arredondada | sala de casa num domingo de manhã | foto da pessoa comum em casa |
| Energia e resultado | escuro, um acento vibrante | sans larga e pesada | academia, desafio | número grande + mockup do produto |

Recomende uma e diga por quê, ligando ao item 1 (público, emoção, consciência).
Depois da escolha, escreva os **tokens** da página: 4 a 6 cores com função
(fundo, superfície, texto, texto suave, destaque, alerta), par de fontes, raio
de borda, estilo de sombra, estilo de foto. Todo o CSS usa esses tokens.

## 3. Guia rápido por nicho (ponto de partida, não regra)

| Nicho | Costuma converter | Cuidado |
|---|---|---|
| Saúde e dor (adulto 35+) | claro ou escuro calmo, foto de gente comum em casa, letra grande, muito contraste | nada de vermelho alarmante; nada de "antes e depois" |
| Emagrecimento feminino | claro, tons quentes ou rosados, fotos de rotina real | evitar corpo "perfeito" de banco de imagem; política do Meta |
| Finanças, renda extra | escuro sóbrio ou branco com verde, números e prints como prova | nada de promessa de ganho; prova só real |
| Maternidade, infantil | claro, cores suaves, ilustração ou foto afetiva | segurança e autoridade (especialista) em destaque |
| Receitas, artesanato | claro, fotos do produto final em close, apetitoso/tátil | a foto do resultado é o argumento: muitas e boas |
| Fitness, desempenho | escuro com acento forte, tipografia pesada, ritmo | não cair no clichê de academia se o público é iniciante |
| Idosos (60+) | claro, letra 18 px+, botões grandes, pouca animação | legibilidade acima de estilo |
| Espiritualidade, bem-estar | tons terrosos ou lavanda, muito respiro | não parecer promessa milagrosa |

## 4. Variar de verdade

Varie entre ofertas, conforme o produto:
- **Fundo base:** claro, escuro, ou alternado — decidido pelo público, não por hábito.
- **Hero:** mockup do produto ao lado / foto grande de fundo com texto por cima /
  vídeo curto (VSL) / pergunta de entrada tipo quiz / headline sozinha e grande.
- **Ritmo das seções:** quantas, em que ordem, quais entram (ver blocos).
- **Componentes:** cartões, linha do tempo, tabela comparativa, abas, lista com
  ícones, galeria de fotos do produto, prints da área de membros.
- **Fotos:** pessoa (qual idade, qual cenário), produto, ilustração, ou mistura.
- **Movimento:** nenhum, sutil (revelar ao rolar) ou marcado — público mais
  velho e páginas de saúde pedem pouco movimento.

**Checagem anti-repetição:** antes de publicar, compare com a última página que
a skill fez (se houver em `~/Documents/Ofertas/*/pagina`). Se a paleta, as
fontes e o hero forem os mesmos, a direção não foi pensada para este produto:
volte ao item 1.

## 5. A página não pode ter cara de IA

Regra do usuário (26/12/2026): ele recusou uma página correta, com foto no topo e blocos alternados, porque
"está com muita cara de IA" e queria que a pessoa "se sinta dentro da viagem". Vale para toda oferta:

- **Parta de uma cena, não de blocos.** Pergunte "o que a pessoa vive quando isso dá certo?" e faça a página
  mostrar isso. Em viagem, a página é o álbum: fotos grandes dos pontos turísticos na ordem do roteiro, com hora
  e uma frase, e depois o produto aparece como a explicação do que ela acabou de ver.
- **Nunca prenda a rolagem.** O usuário achou "muito feia" a versão com a tela fixa trocando de vídeo a cada
  trecho rolado. A página sobe junto com o dedo; no máximo um deslize leve da foto feito só em CSS.
- **Mostre o que a pessoa sonha ver.** Prédio e avenida não vendem viagem: use os cartões-postais mais bonitos
  do lugar. Se o lugar escolhido só tem foto fraca, troque o lugar do exemplo.
- **Sinais de modelo pronto, evite:** seções iguais de título, texto e cartão; botões em pílula; tabela
  comparativa por hábito; três passos numerados; fundo creme; título enorme em toda seção.
- **Confira cada foto ou vídeo do Pixabay:** descarte os gerados por IA e veja nas tags se o lugar é mesmo aquele.
- **Leve no celular:** corte vertical próprio, perto de 100 KB por foto. Preço e botão de compra sempre no topo.
- **Pixabay limita pedidos:** baixe um por vez, com meio segundo de intervalo. No erro 429, espere o `Retry-After`.

## 6. O que não varia (técnica)

Estes pontos valem para qualquer visual, porque são conversão e qualidade:
- Abre rápido no 4G: imagens JPG/WebP ~1200 px e leves, fontes no máximo 2
  famílias, nada de biblioteca pesada sem motivo.
- Celular primeiro: sem rolagem lateral, texto de pelo menos 16 px, botão
  grande que cabe numa linha, botão de compra fixo no topo ou no rodapé.
- Contraste legível (texto e botões) em toda seção, clara ou escura.
- Preço numa fonte só no código; checkout é a verdade.
- Sem rastreamento até a etapa 7.
