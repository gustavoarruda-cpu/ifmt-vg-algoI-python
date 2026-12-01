"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
agenda = []


def adicionar_contato(nome, telefone):
    nome = nome.strip()

    if not nome:
        print("O nome não pode ficar vazio.")
        return

    for contato in agenda:
        if contato["nome"].casefold() == nome.casefold():
            contato["telefone"] = telefone
            print(f"Telefone de {nome} atualizado.")
            break
    else:
        agenda.append({
            "nome": nome,
            "telefone": telefone
        })
        print(f"Contato {nome} adicionado.")

    agenda.sort(key=lambda contato: contato["nome"].casefold())


def remover_contato(nome):
    for contato in agenda:
        if contato["nome"].casefold() == nome.strip().casefold():
            agenda.remove(contato)
            print(f"Contato {contato['nome']} removido.")
            return

    print("Contato não encontrado.")


def mostrar_contatos():
    if not agenda:
        print("\nNenhum contato cadastrado.")
        return

    print("\n--- Agenda ---")
    for contato in agenda:
        print(f"{contato['nome']}: {contato['telefone']}")
    print("--------------")


while True:
    print("\n1 - Adicionar ou atualizar")
    print("2 - Remover")
    print("3 - Mostrar")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        adicionar_contato(nome, telefone)

    elif opcao == "2":
        nome = input("Nome do contato: ")
        remover_contato(nome)

    elif opcao == "3":
        mostrar_contatos()

    elif opcao == "4":
        print("Encerrando...")
        break

    else:
        print("Opção inválida.")
