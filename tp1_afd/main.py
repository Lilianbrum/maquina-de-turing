from dataclasses import dataclass


@dataclass
class AFD:
    estados: set[str]
    alfabeto: set[str]
    inicial: str
    finais: set[str]
    delta: dict[tuple[str, str], str]

    def aceita(self, palavra: str) -> bool:
        estado = self.inicial
        for simbolo in palavra:
            if simbolo not in self.alfabeto:
                return False
            estado = self.delta[estado, simbolo]
        return estado in self.finais


digitos = set("0123456789")
restos = {"0", "1", "2"}
divisiveis = AFD(
    restos | {"inicio"}, digitos, "inicio", {"0"},
    {(q, d): str((10 * int(q if q in restos else "0") + int(d)) % 3)
     for q in restos | {"inicio"} for d in digitos},
)

paridades = {"00", "01", "10", "11"}
pares = AFD(
    paridades, set("ab"), "00", {"00"},
    {(q, "a"): str(1 - int(q[0])) + q[1] for q in paridades}
    | {(q, "b"): q[0] + str(1 - int(q[1])) for q in paridades},
)

comprimentos = {str(n) for n in range(5)}
cinco = AFD(
    comprimentos, {"a"}, "0", {"0"},
    {(q, "a"): str((int(q) + 1) % 5) for q in comprimentos},
)

EXEMPLOS = [
    ("Inteiros decimais divisiveis por 3", divisiveis,
     ["", "0", "12", "101", "0015"], [0, 1, 1, 0, 1]),
    ("Quantidade par de a e quantidade par de b", pares,
     ["", "aabb", "abab", "ab", "aaaabbba"], [1, 1, 1, 0, 0]),
    ("Palavras unarias de comprimento multiplo de 5", cinco,
     ["", "a", "aaaaa", "aaaaaa", "aaaaaaaaaa"], [1, 0, 1, 0, 1]),
]

def main():
    for nome, maquina, palavras, esperados in EXEMPLOS:
        print(nome)
        for palavra, esperado in zip(palavras, esperados):
            obtido = maquina.aceita(palavra)
            if obtido != bool(esperado):
                raise AssertionError(f"Resultado incorreto para {palavra!r}")
            print(f"  {palavra!r}: {obtido}")


if __name__ == "__main__":
    main()
