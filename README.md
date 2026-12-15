# Máquina de Turing

Simulador de Máquina de Turing determinística em Python, desenvolvido como TP4 de Teoria da Computação. A implementação modela os estados, a fita, a posição do cabeçote e as transições.

## Executar

Use Python 3.10 ou superior. O projeto utiliza a biblioteca padrão.

```sh
python main.py
```

O comando verifica 15 casos e encerra com erro se a aceitação ou a fita final divergir do esperado.

## Exemplos do simulador

Na saída de `python main.py`, a entrada aparece entre aspas. `True` indica aceitação e vem acompanhado do conteúdo final da fita. `False` indica rejeição. A entrada vazia aparece como `''`.

| Máquina | Entrada | Aceitação | Fita exibida |
| --- | --- | --- | --- |
| Paridade de bits 1 | `101` | `True` | `101` |
| Paridade de bits 1 | `1101` | `False` | — |
| Quantidades iguais de `a` seguidos de `b` | `aaabbb` | `True` | `XXXYYY` |
| Quantidades iguais de `a` seguidos de `b` | `abab` | `False` | — |
| Soma unária | `11+111` | `True` | `11111` |
| Soma unária | `1+` | `False` | — |

Use `MaquinaTuring.executa(palavra)` para obter o resultado da execução ou `aceita(palavra)` para consultar a aceitação. O caractere `_` representa o branco da fita. Consulte o [relatório do TP4](relatorio.pdf) para ver as convenções e as transições.

## Colaboração

Lilian, Bruna e Geovana podem abrir uma issue por tarefa, criar uma branch e enviar um pull request para `main`. Inclua no PR a referência à issue, o que mudou e o resultado de `python main.py`. Solicite revisão de outra integrante.

O quadro de acompanhamento usa as etapas **A fazer**, **Em andamento**, **Em revisão** e **Concluído**. Mova o cartão para revisão quando o PR estiver pronto e para concluído após a integração.
