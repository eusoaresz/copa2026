from rich import print
from rich.console import Console
from rich.table import Table

from db import buscar_aposta_por_id, atualizar_aposta, listar_apostas

def alterar():
    print("\n[bold yellow]Seleções por ID[/bold yellow]")

    dados = listar_apostas()

    if dados:
        tabela = Table(title="Demonstrativo das Seleções Cadastradas")
        tabela.add_column("ID")
        tabela.add_column("Nome")
        tabela.add_column("Seleção")
        tabela.add_column("Valor")

        for item in dados:
            tabela.add_row(
                str(item["id"]),
                item["nome"],
                item["selecao"],
                f'R$ {item["valor"]:.2f}'
            )

        console = Console()
        console.print(tabela)
    else:
        print("[yellow]Nenhuma aposta cadastrada para exibir.[/yellow]")
        return
    id = input("ID da seleção: ")

    aposta = buscar_aposta_por_id(id)

    if not aposta:
        print("[red]Seleção não encontrada[/red]")
        return

    print("\n[bold yellow]Alteração de Aposta[/bold yellow]")

    nome = input(f"Nome [{aposta['nome']}]: ").strip() or aposta["nome"]
    selecao = input(f"Seleção [{aposta['selecao']}]: ").strip() or aposta["selecao"]

    while True:
        valor_texto = input(f"Valor [{aposta['valor']}]: ").strip()

        if not valor_texto:
            valor = aposta["valor"]
            break

        try:
            valor = float(valor_texto.replace(",", "."))
        except ValueError:
            print("[red]Informe um valor numérico válido.[/red]")
            continue

        if valor < 10:
            print("[red]O valor mínimo da aposta é R$ 10.[/red]")
            continue

        break

    if atualizar_aposta(id, nome, selecao, valor):
        print("[green]Registro alterado![/green]")
    else:
        print("[red]Erro na alteração[/red]")