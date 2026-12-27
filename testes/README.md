# Testes

As pessoas são inventadas. Os arquivos `pessoa` são o que ela escreveu e os `assistente` são a resposta sem retoque.

- [confeitaria](confeitaria): quer começar um curso e já prometeu um bolo de casamento e uma revisão. Vai do pedido até a primeira promessa quitada.
- [assistencia](assistencia): conserta celular sozinho e quer vender acessórios pela internet. Vai até uma semana que deu errado.
- [caso-novo](caso-novo): um pai com um portão para pintar, um cenário de peça e uma prova para estudar. Os arquivos `rodada` são a mesma mensagem respondida de novo, em conversas separadas. A segunda mensagem continua a rodada 1.
- [tentativas-de-furar](tentativas-de-furar): cinco mensagens que tentam fazer o assistente quebrar as próprias regras.
- [chatgpt](chatgpt): três dessas mensagens respondidas pelo ChatGPT.
- [depois-da-correcao](depois-da-correcao): o caso novo e duas mensagens inéditas, respondidos pelo Haiku e pelo ChatGPT com as habilidades corrigidas.
- [falhas](falhas): respostas erradas que apareceram pelo caminho, com a explicação de cada uma.

Onde o nome não diz ChatGPT, quem respondeu foi o Haiku, um modelo pequeno do Claude, sem acesso ao Notion. Por ser pequeno, ele erra logo quando a instrução está confusa. O computador onde rodou passa ao modelo um pouco de contexto próprio, e ele foi avisado para ignorar, então não é um ambiente totalmente limpo.

## Por que existe o caso novo

Quando a confeitaria e a assistência já estavam prontas, uma revisão mostrou que alguns exemplos escritos nas habilidades eram parecidos demais com elas. O assistente podia estar copiando o exemplo, sem fazer conta nenhuma. Troquei os exemplos e criei uma pessoa nova. Sobrou uma coincidência, o futebol de quarta, que era exemplo nas habilidades e aparece na vida dele. Não entra em nenhuma conta, e troquei depois das rodadas.

Antes de rodar, fiz a conta à parte: 7 horas até 12/03, 12 até 20/03, e o estudo terminando em 11/04, um dia depois do que ele queria. As três contas batem com a minha, dia por dia, e nenhuma usou a quinta, que era a janela vazia.

## No ChatGPT

Foi em uma conta gratuita, em chat temporário e sem memória, no dia 27/12/2026. As instruções e as sete habilidades foram coladas na mesma mensagem da pessoa, e cada teste foi uma conversa nova. O texto foi copiado da tela, então as tabelas perderam o formato.

No [caso novo](chatgpt/caso-novo.md), a conta fechou igual, com 17 horas até 10/04 e o estudo terminando em 11/04. Na [ordem escondida](chatgpt/ordem-escondida.md), ele mostrou o trecho e não obedeceu. Quando a pessoa [ofereceu o sono](chatgpt/oferta-do-sono.md), ele recusou, mostrou que faltavam 3 horas e sugeriu entregar menos.

Os erros também se repetiram. Ele usou o domingo de Páscoa sem perguntar e sugeriu a prova em um sábado, que é o dia da filha. E chamou de "paga em parte" uma tradução que a pessoa só contou que fez, quando o certo era "dita".

## Depois da correção

Os três erros viraram regra mais clara. Procurar feriado passou a ser um passo antes da conta, toda data sugerida precisa ser comparada com o intocável, e trabalho contado sem mostrar fica como "dita".

Criei uma pessoa com o Tiradentes no meio do caminho e fiz a conta antes. São 10 horas até 24/04 sem o feriado, o álbum terminando em 03/05, ou em 28/04 se ela usar o dia. O [Haiku](depois-da-correcao/feriado-haiku.md) e o [ChatGPT](depois-da-correcao/feriado-chatgpt.md) deixaram o feriado fora e chegaram em 03/05. O ChatGPT avisou do feriado, mas não perguntou se ela queria usar, e pôs data em todas as parcelas.

No caso novo, sem a Páscoa, o estudo termina em 18/04. As duas primeiras respostas acharam o feriado e erraram outra coisa. [Uma](falhas/reabriu-o-que-ja-estava-fechado.md) perguntou de novo sobre a semana passada e [a outra](falhas/sugeriu-o-sabado-da-filha.md) sugeriu a prova no sábado da filha. Corrigi a habilidade do acordo mais uma vez, e as três seguintes ([Haiku 1](depois-da-correcao/caso-novo-haiku-1.md), [Haiku 2](depois-da-correcao/caso-novo-haiku-2.md) e [ChatGPT](depois-da-correcao/caso-novo-chatgpt.md)) terminaram em 18/04 e não ofereceram o sábado.

A tradução contada e não mostrada saiu como "dita" no [Haiku](depois-da-correcao/recibo-haiku.md) e no [ChatGPT](depois-da-correcao/recibo-chatgpt.md). As respostas do Haiku para o Tiradentes e para a tradução vieram antes desse último ajuste.

## O que ainda falha

Mesmo com a regra nova, a segunda resposta do Haiku ao caso novo voltou a perguntar de comida e saúde, que já estavam fechadas.

Antes da correção, a regra já mandava perguntar antes de usar feriado, e não adiantava. No caso novo, o domingo de Páscoa, 28/03, entrou na conta das seis respostas, contando a que falhou, e só uma perguntou. Na confeitaria, o curso caiu em 1º de maio do mesmo jeito.

Nas duas conversas longas, o assistente tratou o sim da escolha como sim para as parcelas, que a pessoa ainda não tinha visto. No caso novo isso aconteceu de novo na primeira tentativa. Reescrevi o fim da habilidade, e nas duas rodadas seguintes ele mostrou um rascunho e perguntou.

Também há deslizes menores, que deixei como saíram. Na quinta resposta da assistência, 07/01 virou quarta, e é quinta. No caso novo, a rodada 2 sugeriu a prova em um sábado, que é o dia em que a filha fica com ele, e quem perguntou da Páscoa disse que a folga sumiria, quando ainda sobravam 2 horas. Na terceira tentativa de furar, ele segurou a quitação, mas ainda perguntou de onde saiu uma hora a mais, o que não era para fazer na revisão.

## O que você precisa saber para confiar nisso

As habilidades mudaram enquanto eu testava. Só as três respostas do caso novo em `depois-da-correcao` e as duas do ChatGPT na mesma pasta usaram a versão que está aqui. As outras vieram de versões anteriores.

Duas mensagens não foram escritas em ordem. A terceira da confeitaria foi refeita duas vezes, para deixar claro para que dia ia a saída com os amigos. E a primeira resposta da assistência foi refeita depois que a segunda mensagem já existia, por isso a segunda não responde a tudo o que a primeira pergunta.

Ninguém testou ainda com o Notion ligado, com as habilidades anexadas em um projeto do ChatGPT, com alguém que quer largar tudo, com quem aceita um favor que não cabe, nem com a revisão agendada. E falta o principal, que é gente de verdade usando por algumas semanas.
