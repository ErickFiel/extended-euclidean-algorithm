def euclides_estendido(numero_a: int, numero_b: int):

    # Restos da divisão 
    resto_atual = numero_a
    resto_seguinte = numero_b

    # Coeficientes ligados ao numero "a"
    coef_a_atual = 1
    coef_a_seguinte = 0

    # Coeficientes ligados ao numero "b"
    coef_b_atual = 0
    coef_b_seguinte = 1

    while resto_seguinte != 0:
        quociente = resto_atual // resto_seguinte

        # Atualiza restos
        resto_atual, resto_seguinte = (
            resto_seguinte,
            resto_atual - quociente * resto_seguinte,
        )

        # Atualiza coeficientes de numero "a"
        coef_a_atual, coef_a_seguinte = (
            coef_a_seguinte,
            coef_a_atual - quociente * coef_a_seguinte,
        )

        # Atualiza coeficientes de numero "b"
        coef_b_atual, coef_b_seguinte = (
            coef_b_seguinte,
            coef_b_atual - quociente * coef_b_seguinte,
        )

    mdc = resto_atual
    coeficiente_a = coef_a_atual
    coeficiente_b = coef_b_atual

    return mdc, coeficiente_a, coeficiente_b


def exibir_relatorio(numero_a: int, numero_b: int):

    mdc, coef_a, coef_b = euclides_estendido(numero_a, numero_b)
    combinacao = numero_a * coef_a + numero_b * coef_b

    print("----------------------------------------")
    print(f"Par analisado: ({numero_a}, {numero_b})")
    print(f" mdc({numero_a}, {numero_b}) = {mdc}")
    print("Combinação linear encontrada:")
    print(f"   {mdc} = {numero_a} * ({coef_a}) + {numero_b} * ({coef_b})")
    print(f"Verificação numérica: {numero_a} * {coef_a} + {numero_b} * {coef_b} = {combinacao}")
    print("----------------------------------------\n")

# Testes demonstrativos
def testes_rapidos():
    
    pares_teste = [
        (30, 21),
        (99, 78),
        (17, 31),
        (42, 30),
        (101, 23),
        (0, 10),
        (10, 0),
    ]

    for a, b in pares_teste:
        exibir_relatorio(a, b)

# Testes automáticos simples
def testes_assert():

    pares_teste = [
        (30, 21),
        (99, 78),
        (17, 31),
        (42, 30),
        (101, 23),
        (0, 10),
        (10, 0),
        (48, 18),
    ]

    for a, b in pares_teste:
        mdc, x, y = euclides_estendido(a, b)
        
        # Verifica se o mdc está correto
        assert a * x + b * y == mdc, f"Falha na combinação linear para ({a}, {b})"
        
        # Verifica se o mdc divide ambos os números
        if a != 0:
            assert a % mdc == 0, f"mdc não divide {a} para ({a}, {b})"
        if b != 0:
            assert b % mdc == 0, f"mdc não divide {b} para ({a}, {b})"

    print("Todos os testes passaram")


if __name__ == "__main__":
    # Modo demonstrativo
    testes_rapidos()

    # Modo de testes automáticos
    testes_assert()
