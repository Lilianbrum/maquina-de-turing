# Trabalhos de Teoria da Computação

Cada trabalho pode ser executado de forma independente com Python 3.10 ou superior e a biblioteca padrão.

| Trabalho | Código | Instruções | Relatório |
| --- | --- | --- | --- |
| TP1 · Autômato finito determinístico (AFD) | [main.py](tp1_afd/main.py) | [leiame.txt](tp1_afd/leiame.txt) | [PDF](tp1_afd/relatorio.pdf) |
| TP2 · Autômato finito não determinístico (AFN) | [main.py](tp2_afn/main.py) | [leiame.txt](tp2_afn/leiame.txt) | [PDF](tp2_afn/relatorio.pdf) |
| TP3 · Autômato de pilha determinístico (DPDA) | [main.py](tp3_dpda/main.py) | [leiame.txt](tp3_dpda/leiame.txt) | [PDF](tp3_dpda/relatorio.pdf) |
| TP4 · Máquina de Turing (MT) | [main.py](main.py) | [leiame.txt](leiame.txt) | [PDF](relatorio.pdf) |

Para compilar e executar um trabalho, abra o terminal na pasta do seu código e siga os comandos do respectivo leiame.

## Máquina de Turing (TP4)

Simulador de Máquina de Turing determinística em Python, desenvolvido como TP4 de Teoria da Computação. A implementação modela os estados, a fita, a posição do cabeçote e as transições.

### Executar

Use Python 3.10 ou superior. O projeto utiliza a biblioteca padrão.

```sh
python main.py
```

O comando verifica 15 casos e encerra com erro se a aceitação ou a fita final divergir do esperado.

| Exemplo | Entrada | Resultado |
| --- | --- | --- |
| Paridade de bits | `101` | Aceita porque tem dois bits 1 |
| Quantidades iguais | `aaabbb` | Aceita e produz `XXXYYY` na fita |
| Soma unária | `11+111` | Aceita e produz `11111` na fita |

Use `MaquinaTuring.executa(palavra)` para obter o resultado da execução ou `aceita(palavra)` para consultar a aceitação. O caractere `_` representa o branco da fita. Consulte o [relatório do TP4](relatorio.pdf) para ver as convenções e as transições.

## Colaboração

Lilian, Bruna e Geovana podem abrir uma issue por tarefa, criar uma branch e enviar um pull request para `main`. Inclua no PR a referência à issue, o que mudou e o resultado de `python main.py`. Solicite revisão de outra integrante.

O quadro de acompanhamento usa as etapas **A fazer**, **Em andamento**, **Em revisão** e **Concluído**. Mova o cartão para revisão quando o PR estiver pronto e para concluído após a integração.
