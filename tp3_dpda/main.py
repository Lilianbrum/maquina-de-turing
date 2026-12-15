from dataclasses import dataclass


@dataclass
class DPDA:
    estados: set[str]
    alfabeto: set[str]
    alfabeto_pilha: set[str]
    inicial: str
    fundo: str
    finais: set[str]
    # None representa epsilon. Na substituicao, o topo fica a direita.
    delta: dict[tuple[str, str | None, str], tuple[str, tuple[str, ...]]]

    def __post_init__(self):
        for estado, simbolo, topo in self.delta:
            if simbolo is not None and (estado, None, topo) in self.delta:
                raise ValueError("Conflito entre transicao epsilon e leitura.")

    def aceita(self, palavra: str, *, limite: int | None = None) -> bool:
        if not set(palavra) <= self.alfabeto:
            return False
        estado, indice, passos = self.inicial, 0, 0
        pilha = [self.fundo]
        while True:
            if indice == len(palavra) and estado in self.finais:
                return True
            if not pilha:
                return False

            topo = pilha[-1]
            simbolo = palavra[indice] if indice < len(palavra) else None
            regra = self.delta.get((estado, None, topo))
            consome = regra is None and simbolo is not None
            if consome:
                regra = self.delta.get((estado, simbolo, topo))
            if regra is None:
                return False
            if limite is not None and passos >= limite:
                raise TimeoutError("Limite de transicoes do DPDA atingido.")

            estado, substituicao = regra
            pilha.pop()
            pilha.extend(substituicao)
            indice += int(consome)
            passos += 1


pilha_pal = set("Zab")
palindromos = DPDA(
    {"empilha", "confere", "fim"}, set("abc"), pilha_pal, "empilha", "Z", {"fim"},
    {("empilha", c, topo): ("empilha", (topo, c))
     for c in "ab" for topo in pilha_pal}
    | {("empilha", "c", topo): ("confere", (topo,)) for topo in pilha_pal}
    | {("confere", c, c): ("confere", ()) for c in "ab"}
    | {("confere", None, "Z"): ("fim", ("Z",))},
)

balanceados = DPDA(
    {"inicio", "empilha", "desempilha", "fim"}, set("ab"), set("ZA"),
    "inicio", "Z", {"inicio", "fim"},
    {("inicio", "a", "Z"): ("empilha", ("Z", "A")),
     ("empilha", "a", "A"): ("empilha", ("A", "A")),
     ("empilha", "b", "A"): ("desempilha", ()),
     ("desempilha", "b", "A"): ("desempilha", ()),
     ("desempilha", None, "Z"): ("fim", ("Z",))},
)

parenteses = DPDA(
    {"vazio", "aberto", "verifica"}, set("()"), set("ZA"), "vazio", "Z", {"vazio"},
    {("vazio", "(", "Z"): ("aberto", ("Z", "A")),
     ("aberto", "(", "A"): ("aberto", ("A", "A")),
     ("aberto", ")", "A"): ("verifica", ()),
     ("verifica", None, "Z"): ("vazio", ("Z",)),
     ("verifica", None, "A"): ("aberto", ("A",))},
)

EXEMPLOS = [
    ("Palindromos com marcador central c", palindromos,
     ["c", "abcba", "acb", "abba", "acc"], [1, 1, 0, 0, 0]),
    ("Palavras a^n b^n, com n >= 0", balanceados,
     ["", "ab", "aaabbb", "aab", "abab"], [1, 1, 1, 0, 0]),
    ("Sequencias de parenteses balanceados", parenteses,
     ["", "(()())", "()()", "())(", "(()"], [1, 1, 1, 0, 0]),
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
