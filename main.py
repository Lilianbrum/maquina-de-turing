from dataclasses import dataclass


@dataclass(frozen=True)
class Resultado:
    aceita: bool
    fita: str


@dataclass
class MaquinaTuring:
    estados: set[str]
    alfabeto: set[str]
    alfabeto_fita: set[str]
    branco: str
    inicial: str
    aceitacao: str
    rejeicao: str
    # Uma regra produz estado, simbolo escrito e deslocamento (-1, 0 ou 1).
    delta: dict[tuple[str, str], tuple[str, str, int]]

    def executa(self, palavra: str, *, limite: int | None = None) -> Resultado:
        if not set(palavra) <= self.alfabeto:
            return Resultado(False, palavra)
        fita = dict(enumerate(palavra))
        cabeca, estado, passos = 0, self.inicial, 0
        while estado not in {self.aceitacao, self.rejeicao}:
            lido = fita.get(cabeca, self.branco)
            regra = self.delta.get((estado, lido))
            if regra is None:
                estado = self.rejeicao
                break
            if limite is not None and passos >= limite:
                raise TimeoutError("Limite de transicoes da maquina de Turing atingido.")

            estado, escrito, movimento = regra
            if escrito == self.branco:
                fita.pop(cabeca, None)
            else:
                fita[cabeca] = escrito
            cabeca += movimento
            passos += 1

        saida = "".join(
            fita.get(posicao, self.branco)
            for posicao in range(min(fita), max(fita) + 1)
        ) if fita else ""
        return Resultado(estado == self.aceitacao, saida)

    def aceita(self, palavra: str, *, limite: int | None = None) -> bool:
        return self.executa(palavra, limite=limite).aceita


par = MaquinaTuring(
    {"par", "impar", "sim", "nao"}, set("01"), set("01_"), "_", "par", "sim", "nao",
    {("par", "0"): ("par", "0", 1), ("par", "1"): ("impar", "1", 1),
     ("impar", "0"): ("impar", "0", 1), ("impar", "1"): ("par", "1", 1),
     ("par", "_"): ("sim", "_", 0), ("impar", "_"): ("nao", "_", 0)},
)

igual = MaquinaTuring(
    {"procura_a", "procura_b", "volta", "confere", "sim", "nao"},
    set("ab"), set("abXY_"), "_", "procura_a", "sim", "nao",
    {("procura_a", "X"): ("procura_a", "X", 1),
     ("procura_a", "a"): ("procura_b", "X", 1),
     ("procura_a", "Y"): ("confere", "Y", 1),
     ("procura_a", "_"): ("sim", "_", 0),
     ("procura_b", "a"): ("procura_b", "a", 1),
     ("procura_b", "Y"): ("procura_b", "Y", 1),
     ("procura_b", "b"): ("volta", "Y", -1),
     ("volta", "_"): ("procura_a", "_", 1),
     ("confere", "Y"): ("confere", "Y", 1),
     ("confere", "_"): ("sim", "_", 0)}
    | {("volta", simbolo): ("volta", simbolo, -1) for simbolo in "abXY"},
)

# Troca + por 1 e apaga o ultimo 1, produzindo a soma sem lacunas.
soma = MaquinaTuring(
    {"esquerda", "primeiro", "separador", "direita", "apaga", "sim", "nao"},
    set("1+"), set("1+_"), "_", "esquerda", "sim", "nao",
    {("esquerda", "1"): ("separador", "1", 1),
     ("separador", "1"): ("separador", "1", 1),
     ("separador", "+"): ("primeiro", "1", 1),
     ("primeiro", "1"): ("direita", "1", 1),
     ("direita", "1"): ("direita", "1", 1),
     ("direita", "_"): ("apaga", "_", -1),
     ("apaga", "1"): ("sim", "_", 0)},
)

EXEMPLOS = [
    ("Binarios com quantidade par de 1", par,
     ["", "101", "1111", "1", "1101", "0" * 32, "10" * 16,
      "10" * 16 + "1", "102", "1_1"],
     [1, 1, 1, 0, 0, 1, 1, 0, 0, 0]),
    ("Palavras a^n b^n, com n >= 0", igual,
     ["", "ab", "aaabbb", "aab", "abab", "a" * 16 + "b" * 16,
      "a" * 16 + "b" * 15, "abx", "ba"],
     [1, 1, 1, 0, 0, 1, 0, 0, 0]),
    ("Soma unaria 1^m+1^n, com m e n positivos", soma,
     ["1+1", "11+111", "111+1", "1+", "1+1+1"], [1, 1, 1, 0, 0]),
]
FITA_ESPERADA = [["", "101", "1111", None, None, "0" * 32, "10" * 16, None, None, None],
                 ["", "XY", "XXXYYY", None, None, "X" * 16 + "Y" * 16, None, None, None],
                 ["11", "11111", "1111", None, None]]

def main():
    for grupo, (nome, maquina, palavras, esperados) in enumerate(EXEMPLOS):
        print(nome)
        for indice, (palavra, esperado) in enumerate(zip(palavras, esperados)):
            obtido = maquina.aceita(palavra)
            if obtido != bool(esperado):
                raise AssertionError(f"Resultado incorreto para {palavra!r}")
            linha = f"  {palavra!r}: {obtido}"
            if obtido:
                fita = maquina.executa(palavra).fita
                if fita != FITA_ESPERADA[grupo][indice]:
                    raise AssertionError(f"Fita incorreta para {palavra!r}: {fita!r}")
                linha += f" | fita: {fita!r}"
            print(linha)


if __name__ == "__main__":
    main()
