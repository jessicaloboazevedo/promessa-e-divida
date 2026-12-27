# Como montar o planner no Notion

São sete bases, cada uma com um CSV nesta pasta. Os dados são de uma pessoa inventada, a mesma da conversa da confeitaria.

1. Crie uma página vazia e, dentro dela, importe os CSVs um por um (menu da página, Importar, CSV).
2. Em cada base, troque o tipo das colunas. Datas viram Data, horas viram Número, as colunas com pergunta (`Data muda?`, `Fica vazia?`, `Quita?`) viram Caixa de seleção e `Situação`, `Saída` e `Origem` viram Seleção.
3. Em Parcelas, Conversas e Recibos, transforme a coluna `Promessa` em Relação com a Fila e ligue a opção de mostrar também na Fila. Sem ela, o passo 5 não funciona. Em Parcelas, transforme também `Horário` em Relação com Horas.
4. Em Horas, crie a fórmula `Vale?`:

```
or(prop("Origem") == "Livre", prop("Origem") == "Troca")
```

5. Na Fila, crie um Rollup chamado `Recibos que quitam`, que olha a relação com Recibos, a coluna `Quita?`, e conta as marcadas. Depois crie a fórmula `Dita sem recibo`:

```
and(prop("Situação") == "Quitada", prop("Recibos que quitam") == 0)
```

Se ela marcar alguma linha, a promessa foi dada como paga e ninguém confirmou.

6. Em Parcelas, crie mais duas visões, uma de Calendário e uma de Linha do tempo, as duas pela coluna `Data`. Parcela sem data não aparece no calendário, e está certo assim, porque só a semana seguinte leva data.

7. Cole `habilidades/00-como-eu-trabalho.md` nas instruções do assistente e cadastre as outras sete habilidades.

Quando for usar com a sua semana, apague as linhas de exemplo e comece pela conversa `quem-esta-na-fila`. As datas das parcelas ficam vazias até você escolher a saída de cada promessa.

Para conferir os CSVs antes de importar:

```bash
python3 planner/conferir.py
```

Ele avisa quando uma hora foi usada duas vezes, quando uma parcela caiu em hora que não vale, quando o dia da semana não bate com a data e quando uma promessa está quitada sem recibo.
