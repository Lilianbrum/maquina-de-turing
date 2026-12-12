# Máquina de Turing

Simulador de Máquina de Turing determinística em Python, desenvolvido como TP4 de Teoria da Computação. A implementação modela os estados, a fita, a posição do cabeçote e as transições.

## Executar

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

## Limite de execução

O parâmetro opcional `limite` define o máximo de transições que a máquina pode executar. Se uma transição adicional for necessária, o simulador lança `TimeoutError`. Uma entrada com símbolos fora do alfabeto é rejeitada, e uma configuração sem transição definida encerra em rejeição.

```python
from main import soma

resultado = soma.executa("11+111", limite=100)
print(resultado.aceita, resultado.fita)  # True 11111
```


## Colaboração

Lilian, Bruna e Geovana podem abrir uma issue por tarefa, criar uma branch e enviar um pull request para `main`. Inclua no PR a referência à issue, o que mudou e o resultado de `python main.py`. Solicite revisão de outra integrante.

O quadro de acompanhamento usa as etapas **A fazer**, **Em andamento**, **Em revisão** e **Concluído**. Mova o cartão para revisão quando o PR estiver pronto e para concluído após a integração.
