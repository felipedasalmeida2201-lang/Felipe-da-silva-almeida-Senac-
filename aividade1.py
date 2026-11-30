# TechStock 2.0 - Controle de estoque da TechPoint

estoque = {
    "1": {
        "nome": "Teclado Mecânico",
        "quantidade": 10,
        "preco": 250.00,
        "minimo": 3,
    },
    "2": {
        "nome": "Mouse Gamer",
        "quantidade": 25,
        "preco": 120.00,
        "minimo": 5,
    },
}

qtd_entradas = 0
qtd_vendas = 0
unidades_vendidas = 0
faturamento = 0.0


def ler_inteiro(mensagem, minimo=None):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Erro: digite um número inteiro válido.")
            continue

        if minimo is not None and valor < minimo:
            print(f"Erro: o valor deve ser igual ou maior que {minimo}.")
            continue

        return valor


def ler_preco(mensagem):
    while True:
        texto = input(mensagem).strip().replace(",", ".")

        try:
            valor = float(texto)
        except ValueError:
            print("Erro: digite um preço válido.")
            continue

        if valor <= 0:
            print("Erro: o preço deve ser maior que zero.")
            continue

        return round(valor, 2)


def listar_produtos():
    if not estoque:
        print("\nO estoque está vazio.")
        return

    print("\n--- Produtos em estoque ---")

    for codigo, dados in estoque.items():
        situacao = ""
        if dados["quantidade"] <= dados["minimo"]:
            situacao = " - ESTOQUE BAIXO"

        print(
            f"[{codigo}] {dados['nome']} | "
            f"Quantidade: {dados['quantidade']} | "
            f"Preço: R$ {dados['preco']:.2f} | "
            f"Mínimo: {dados['minimo']}{situacao}"
        )


def escolher_produto():
    listar_produtos()

    if not estoque:
        return None

    codigo = input("\nInforme o código do produto: ").strip()

    if codigo not in estoque:
        print("Produto não encontrado.")
        return None

    return codigo


def cadastrar_produto():
    codigo = input("\nCódigo do produto: ").strip()

    if not codigo:
        print("Erro: o código não pode ficar vazio.")
        return

    if codigo in estoque:
        print("Esse código já está cadastrado.")
        return

    nome = input("Nome do produto: ").strip()
    while not nome:
        print("Erro: o nome não pode ficar vazio.")
        nome = input("Nome do produto: ").strip()

    quantidade = ler_inteiro("Quantidade inicial: ", 0)
    preco = ler_preco("Preço unitário (exemplo: 49,90): R$ ")
    minimo = ler_inteiro("Estoque mínimo: ", 0)

    estoque[codigo] = {
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco,
        "minimo": minimo,
    }

    print("Produto cadastrado com sucesso.")


def registrar_entrada():
    global qtd_entradas

    codigo = escolher_produto()
    if codigo is None:
        return

    entrada = ler_inteiro("Quantas unidades chegaram? ", 1)
    estoque[codigo]["quantidade"] += entrada
    qtd_entradas += 1

    print(
        "Entrada registrada. Estoque atual:",
        estoque[codigo]["quantidade"],
    )


def registrar_venda():
    global qtd_vendas, unidades_vendidas, faturamento

    codigo = escolher_produto()
    if codigo is None:
        return

    quantidade_disponivel = estoque[codigo]["quantidade"]

    if quantidade_disponivel == 0:
        print("Não é possível vender: o produto está sem estoque.")
        return

    saida = ler_inteiro(
        f"Quantas unidades foram vendidas (1 a {quantidade_disponivel})? ",
        1,
    )

    while saida > quantidade_disponivel:
        print(
            f"Erro: existem apenas {quantidade_disponivel} unidade(s) em estoque."
        )
        saida = ler_inteiro(
            f"Quantas unidades foram vendidas (1 a {quantidade_disponivel})? ",
            1,
        )

    produto = estoque[codigo]
    produto["quantidade"] -= saida
    qtd_vendas += 1
    unidades_vendidas += saida
    faturamento += saida * produto["preco"]

    print("Venda registrada. Estoque atual:", produto["quantidade"])


def mostrar_ficha():
    codigo = escolher_produto()
    if codigo is None:
        return

    dados = estoque[codigo]
    valor_total = round(dados["preco"] * dados["quantidade"], 2)

    print("\n------- Ficha do produto -------")
    print("Código:", codigo)
    print("Nome:", dados["nome"])
    print(f"Preço unitário: R$ {dados['preco']:.2f}")
    print("Quantidade:", dados["quantidade"])
    print(f"Valor total em estoque: R$ {valor_total:.2f}")

    if dados["quantidade"] <= dados["minimo"]:
        print("Situação: ATENÇÃO - estoque baixo")
    else:
        print("Situação: estoque adequado")

    print("--------------------------------")


def mostrar_grafico():
    codigo = escolher_produto()
    if codigo is None:
        return

    dados = estoque[codigo]
    quantidade = dados["quantidade"]
    minimo = dados["minimo"]

    # O limite evita que estoques muito grandes baguncem o gráfico.
    barra_estoque = "#" * min(quantidade, 50)
    barra_minima = "#" * min(minimo, 50)

    if quantidade > 50:
        barra_estoque += "..."
    if minimo > 50:
        barra_minima += "..."

    print("Estoque:", barra_estoque, quantidade)
    print("Mínimo: ", barra_minima, minimo)


def registrar_vendas_sequencia():
    global qtd_vendas, unidades_vendidas, faturamento

    codigo = escolher_produto()
    if codigo is None:
        return

    total_vendas = ler_inteiro("Quantas vendas serão registradas? ", 1)
    produto = estoque[codigo]

    for numero in range(1, total_vendas + 1):
        if produto["quantidade"] == 0:
            print("O estoque acabou. Não há mais unidades para vender.")
            break

        print(f"\nVenda {numero}")
        quantidade_disponivel = produto["quantidade"]
        saida = ler_inteiro(
            f"Unidades vendidas (1 a {quantidade_disponivel}): ",
            1,
        )

        if saida > quantidade_disponivel:
            print("Venda ignorada: quantidade maior que o estoque.")
            continue

        produto["quantidade"] -= saida
        qtd_vendas += 1
        unidades_vendidas += saida
        faturamento += saida * produto["preco"]

        print("Venda registrada. Estoque atual:", produto["quantidade"])


def fazer_inventario():
    codigo = escolher_produto()
    if codigo is None:
        return

    prateleiras = ler_inteiro("Quantas prateleiras existem? ", 1)
    caixas = ler_inteiro("Quantas caixas há em cada prateleira? ", 1)
    total_contado = 0

    for numero_prateleira in range(1, prateleiras + 1):
        soma_prateleira = 0

        for numero_caixa in range(1, caixas + 1):
            print(
                f"Prateleira {numero_prateleira} - "
                f"caixa {numero_caixa}"
            )
            unidades = ler_inteiro("Unidades na caixa: ", 0)
            soma_prateleira += unidades

        print(
            f"Total da prateleira {numero_prateleira}:",
            soma_prateleira,
        )
        total_contado += soma_prateleira

    quantidade_sistema = estoque[codigo]["quantidade"]
    print(
        f"Total contado: {total_contado} | "
        f"No sistema: {quantidade_sistema}"
    )

    if total_contado == quantidade_sistema:
        print("A contagem confere com o sistema.")
    else:
        diferenca = total_contado - quantidade_sistema
        sinal = "a mais" if diferenca > 0 else "a menos"
        print(
            f"Diferença: {abs(diferenca)} unidade(s) {sinal}. "
            "O estoque foi ajustado."
        )
        estoque[codigo]["quantidade"] = total_contado


def mostrar_relatorio():
    print("\n------- Relatório do dia -------")
    print("Entradas registradas:", qtd_entradas)
    print("Vendas registradas:", qtd_vendas)
    print("Unidades vendidas:", unidades_vendidas)
    print(f"Faturamento: R$ {faturamento:.2f}")

    if qtd_vendas > 0:
        media = unidades_vendidas / qtd_vendas
        print(f"Média por venda: {media:.1f} unidade(s)")

    print("--------------------------------")


def exibir_menu():
    print("\n============ MENU ============")
    print("[1] Registrar entrada")
    print("[2] Registrar venda")
    print("[3] Vendas em sequência")
    print("[4] Ficha do produto")
    print("[5] Gráfico do estoque")
    print("[6] Inventário por prateleira")
    print("[7] Relatório do dia")
    print("[8] Cadastrar produto")
    print("[9] Listar produtos")
    print("[0] Sair")


def menu():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            registrar_entrada()
        elif opcao == "2":
            registrar_venda()
        elif opcao == "3":
            registrar_vendas_sequencia()
        elif opcao == "4":
            mostrar_ficha()
        elif opcao == "5":
            mostrar_grafico()
        elif opcao == "6":
            fazer_inventario()
        elif opcao == "7":
            mostrar_relatorio()
        elif opcao == "8":
            cadastrar_produto()
        elif opcao == "9":
            listar_produtos()
        elif opcao == "0":
            print("Encerrando o TechStock. Até logo!")
            break
        else:
            print("Opção inválida. Escolha uma opção exibida no menu.")


if __name__ == "__main__":
    print("=================================")
    print("   TECHSTOCK 2.0 - TECHPOINT")
    print("=================================")
    menu()
