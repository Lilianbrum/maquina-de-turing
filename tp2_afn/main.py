from dataclasses import dataclass


@dataclass
class AFN:
    estados: set[str]
    alfabeto: set[str]
    iniciais: set[str]
    finais: set[str]
    delta: dict[tuple[str, str], set[str]]

    def aceita(self, palavra: str) -> bool:
        ativos = self.iniciais.copy()
        for simbolo in palavra:
            if simbolo not in self.alfabeto:
                return False
            ativos = {
                destino for estado in ativos
                for destino in self.delta.get((estado, simbolo), set())
            }
        return bool(ativos & self.finais)


figura = AFN(
    {"q0", "q1", "q2"}, set("01"), {"q0"}, {"q2"},
    {("q0", "0"): {"q0", "q1"}, ("q0", "1"): {"q0"}, ("q1", "1"): {"q2"}},
)

digitos = set("0123456789")
reais = AFN(
    {"inicio", "sinal", "inteira", "ponto", "fracionaria"},
    digitos | set("+-."),
    {"inicio"},
    {"fracionaria"},
    {(q, d): {"inteira"} for q in ("inicio", "sinal", "inteira") for d in digitos}
    | {(q, d): {"fracionaria"} for q in ("ponto", "fracionaria") for d in digitos}
    | {("inicio", "+"): {"sinal"}, ("inicio", "-"): {"sinal"},
       ("inteira", "."): {"ponto"}},
)

# q0 continua lendo e pode adivinhar onde comeca o sufixo.
sufixo = AFN(
    {f"q{i}" for i in range(5)}, set("ab"), {"q0"}, {"q4"},
    {("q0", "a"): {"q0", "q1"}, ("q0", "b"): {"q0"},
     ("q1", "b"): {"q2"}, ("q2", "b"): {"q3"}, ("q3", "a"): {"q4"}},
)

EXEMPLOS = [
    ("Palavras binarias terminadas em 01 (AFN da figura)", figura,
     ["", "01", "1101", "010", "111"], [0, 1, 1, 0, 0]),
    ("Numeros em notacao decimal com ponto", reais,
     ["+12.5", "-0.25", "3.14", "12", "-.5"], [1, 1, 1, 0, 0]),
    ("Palavras sobre a e b terminadas em abba", sufixo,
     ["abba", "babba", "abbaa", "abb", ""], [1, 1, 0, 0, 0]),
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
