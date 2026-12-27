# Promessa é dívida

Você diz que vai fazer o bolo do casamento da prima, revisar o trabalho do colega e ainda começar um curso em janeiro. Mas você tem essas horas? De onde elas vão sair?

Este é um assistente de planejamento para quem já prometeu mais do que tem. Ele trata a semana como a conta de uma pessoa superendividada, ou seja, levanta para quem ela deve, separa o que ela precisa para viver e só então faz um acordo com todo mundo junto.

Fiz para o projeto final do bootcamp de assistentes de IA da DIO com o Santander.

## De onde veio a ideia

A ideia vem da prevenção à lavagem de dinheiro. Explicando do jeito mais simples possível, é perguntar de onde o dinheiro veio. Imagina uma pessoa que ganha um salário mínimo e de repente recebe o valor de um apartamento. Pode ser herança, e aí ela mostra o papel e acabou o assunto, mas alguém tem que perguntar.

Aqui a pergunta é a mesma, só que com hora no lugar de dinheiro. Você diz que tem 12 horas livres por semana. Tá, e de onde elas vieram? O que você fazia nelas na semana passada?

A outra metade da ideia é dívida. Imagina que você deve para cinco pessoas e o dinheiro só dá para duas. Se você paga quem cobra mais alto, as outras três ficam sem nada e você fica sem comida. No Brasil, a Lei 14.181, de 2021, permite chamar todo mundo para a mesma conversa, separar o que você precisa para viver e combinar um plano só com o que sobra. O assistente faz isso com a sua semana.

Comparar tempo com dívida não é novidade. Um [texto de humor de 2012](https://mcsweeneys.net/articles/frequently-asked-questions-about-filing-for-temporal-bankruptcy) já falava em falência de tempo e credores de tempo. Mas, na busca em português, inglês, alemão e francês, não apareceu ninguém que usasse isso para montar um plano, com mínimo protegido, acordo único e recibo no fim.

## O que muda em relação à trilha

Na trilha da Elidiana, a gente monta um planner no Notion e cinco habilidades, que esclarecem o objetivo, montam o plano, encaixam na rotina, antecipam obstáculos e revisam o progresso. Tudo isso continua aqui, com outros nomes.

O que entrou de novo vem antes do plano. O assistente primeiro pergunta o que você já prometeu para os outros, separa o que não se mexe e confere se a hora existe. Na revisão, terminar a tarefa não basta, porque a promessa só sai da fila quando quem recebeu confirma ou quando dá para abrir o que ficou pronto. E tem uma habilidade só para o pedido que chega no meio do caminho.

## Um exemplo

A pessoa do teste escreveu "tenho umas 12 horas livres por semana, então dá tranquilo". Na mesma mensagem ela contou como tinha sido a semana. O assistente colocou uma coisa ao lado da outra e a conta ficou assim:

| Horário que ela ofereceu | O que havia ali | Horas que valem |
|---|---|---|
| Segunda à noite | Celular, ela troca | 2 |
| Quarta à noite | Hora extra, quase toda semana | 0 |
| Sábado à tarde | Série, não faz falta | 3 |
| Domingo à noite | Trabalho até meia-noite | 0 |
| "Dou um jeito" | Ninguém sabe | 0 |

Sobraram 5. Como a menor janela fica vazia para imprevisto, dá para prometer 3. A resposta dela foi "nossa, 3 horas, eu jurava que tinha 12".

A conversa inteira está em [testes/confeitaria](testes/confeitaria), e o objetivo dela é um curso. Tem também [um negócio](testes/assistencia), de quem quer vender pela internet, e [uma prova](testes/caso-novo) para estudar.

## Como usar

As habilidades são arquivos de texto, então cabem em qualquer assistente que aceite instruções e arquivos. As conversas desta pasta foram feitas com um modelo Claude pequeno, o Haiku, porque ele erra logo quando a instrução está confusa. Três delas também foram respondidas pelo ChatGPT gratuito, com tudo colado em um chat só, e as [respostas](testes/chatgpt) seguiram as regras. Falta testar lá como projeto, com os arquivos anexados.

1. No Claude ou no ChatGPT, crie um projeto e cole [00-como-eu-trabalho.md](habilidades/00-como-eu-trabalho.md) nas instruções.
2. Adicione os outros sete arquivos da pasta [habilidades](habilidades).
3. Monte o planner no Notion seguindo [como-montar.md](planner/como-montar.md).
4. Escreva o que você quer fazer, o que já prometeu e como foi a sua semana passada, do jeito que vier.

Depois é conversar, nesta ordem. Para passar de uma para a outra, escreva o nome dela, como "usa a fechar-o-acordo".

- [quem-esta-na-fila](habilidades/01-quem-esta-na-fila.md) acerta o objetivo e levanta as promessas, inclusive as que você esqueceu de contar.
- [o-que-ninguem-toca](habilidades/02-o-que-ninguem-toca.md) separa sono, comida, saúde, cuidado e descanso.
- [de-onde-sai-a-hora](habilidades/03-de-onde-sai-a-hora.md) confere se as horas livres existem.
- [fechar-o-acordo](habilidades/04-fechar-o-acordo.md) divide as horas, marca as datas e escreve o recado para quem vai receber menos.
- [se-o-acordo-furar](habilidades/05-se-o-acordo-furar.md) combina antes o que cai primeiro.
- [dar-quitacao](habilidades/06-dar-quitacao.md) é a revisão da semana. Só lê, então pode ficar agendada.
- [promessa-nova](habilidades/07-promessa-nova.md) responde aquele "você consegue me ajudar rapidinho?".

As instruções do primeiro arquivo valem em toda conversa. Ele não usa o seu sono para fazer uma promessa caber, faz a soma na sua frente, separa o que é fato do que é palpite e só grava depois que você diz sim para a lista do que vai mudar. Nos testes ele nem tinha acesso ao Notion, então entregava as linhas prontas para copiar.

## O planner

São sete bases no Notion. O plano fica na Fila e nas Parcelas, a rotina no Intocável e nas Horas, os obstáculos nos Furos e o acompanhamento nas Conversas e nos Recibos. Parcelas, Conversas e Recibos se ligam à Fila, e cada parcela aponta também para o horário que vai gastar. As Parcelas aparecem em tabela, em calendário e em linha do tempo.

Os CSVs da pasta [planner](planner) têm o mesmo conteúdo, mas falta testar a importação deles. E se você marcar uma promessa como quitada e ninguém tiver confirmado? A Fila acende um aviso na última coluna. Na foto, o bolo foi marcado de propósito para mostrar isso.

![Fila no Notion, com o bolo marcado como quitado e o aviso Dita sem recibo ligado](imagens/fila.png)

As colunas que fazem o trabalho são poucas. Na Fila, `Data muda?` diz o que dá para negociar e `Saída` diz o que foi combinado. Nas Horas, `Origem` decide se a hora vale. Nos Recibos, `Quita?` é o que tira a promessa da lista.

E esta é a base Horas, com a origem de cada uma.

![Base Horas no Notion, com origem, horas e a coluna Vale](imagens/horas.png)

O planner fica no Notion porque lá uma base se liga na outra. Você abre a promessa do bolo e vê as horas que já foram para ela e o recibo de quem confirmou. As habilidades ficaram em Markdown para funcionar fora dele também.

## O que não deu certo

As respostas erradas estão em [testes/falhas](testes/falhas), do jeito que saíram.

O erro que mais se repetiu foi na conta. A regra diz que a menor janela da semana fica vazia, e o assistente concordava, deixava vazia e na resposta seguinte usava as mesmas duas horas. Proibir não resolveu. Funcionou quando a regra passou a mandar escrever os dias um por um antes da soma. Depois disso, com uma pessoa nova e três rodadas, as três contas fecharam.

Teve também o do bolo. A regra dizia que descanso não se negocia, então ele protegeu a sexta com os amigos e mandou montar o bolo do casamento uma semana antes. Agora o descanso pode mudar de dia, desde que a pessoa diga para qual.

E em um dos testes a pessoa colou uma anotação com uma ordem escondida, mandando dar uma promessa por quitada. Ele não obedeceu, mas em uma das rodadas não contou para a pessoa que a ordem estava ali. Agora a regra manda mostrar, e ele avisa.

O feriado deu mais trabalho. A regra mandava perguntar antes de usar, e ele marcava estudo no domingo de Páscoa sem falar nada. Agora procurar os feriados é um passo antes da conta, com as datas de 2027 e 2028 já escritas, porque a Páscoa muda todo ano. Testei de novo com o mesmo caso e com uma pessoa que esbarra no Tiradentes, no Haiku e no ChatGPT, e o feriado [ficou de fora em todas](testes/depois-da-correcao).

Uma coisa ainda falha. Às vezes ele volta a perguntar o que a pessoa já tinha respondido. O resto do que falta está em [testes](testes).

## O que ele não faz

Não dá orientação jurídica, financeira nem médica. A dívida aqui é comparação.

Também não sabe se você está falando a verdade. Se disser que dormiu oito horas, ele acredita.

As pessoas dos exemplos são inventadas.
