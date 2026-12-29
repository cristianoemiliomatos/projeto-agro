from src.order_router import listar_areas, criar_area, deletar_area
from models.models import AreaInput
from database.connect import connect
while True:
    print("\n")
    print("|--------------------------|")
    print("| CENTRAL DE MONITORAMENTO |")
    print("|--------------------------|")

    print("\n")
    
    print("1 - Listar areas")
    print("2 - Cadastrar areas")
    print("3 - excluir area")
    print("4 - Atualizar area")

    opcao = int(input("Digite a opção que você deseja: "))

    if opcao == 1:
        areas = listar_areas()
        for id_area, nome, tamanho, cultura in areas['areas']:
            print(f"{id_area} - {nome} - {tamanho} - {cultura}")
    if opcao == 2:

        nome = input("Digite o nome da area: ")
        tamanho = float(input("Digite o tamanho: "))
        cultura = input("Digite o nome da cultura: ")
        area = AreaInput(nome=nome,tamanho=tamanho,cultura=cultura)
        criar_area(area)
    if opcao == 3:
        id = int(input("Digite o id da area: "))
        deletar_area(id)

    if opcao == 4:
        while True:
            print("\n1 - atualizar nome de area")
            print("2 - atualizar tamanho de area")
            print("3 - atualizar cultura de area")
            print("4 - Sair")

            sub_opcao = int(input("Digite a opção que você deseja: "))
            if sub_opcao == 4:
                break

            campos = {
                1: ("nome", "novo nome"),
                2: ("tamanho", "novo tamanho"),
                3: ("cultura", "nova cultura"),
            }
            if sub_opcao not in campos:
                print("Opção inválida.")
                continue

            coluna, label = campos[sub_opcao]
            id_area = int(input("Digite o id da area: "))
            valor = input(f"Digite o(a) {label}: ")
            if coluna == "tamanho":
                valor = float(valor)

            conexao = connect()
            cursor = conexao.cursor()
            try:
                cursor.execute(
                    f"UPDATE area SET {coluna} = %s WHERE id = %s",
                    (valor, id_area),
                )
                conexao.commit()
                if cursor.rowcount == 0:
                    print("Área não encontrada.")
                else:
                    print("Área atualizada com sucesso!")
            except Exception:
                conexao.rollback()
                raise
            finally:
                cursor.close()
                conexao.close()






