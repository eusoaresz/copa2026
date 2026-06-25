from rich.table import Table
from rich.console import Console

from db import listar_apostas

def listar():
    dados = listar_apostas()

    tabela = Table(title="Apostas Cadastradas")

    tabela.add_column("ID")
    tabela.add_column("Nome")
    tabela.add_column("Seleção")
    tabela.add_column("Valor")

    if not dados:
        console = Console()
        console.print("[yellow]Nenhuma aposta cadastrada.[/yellow]")
        return

    for item in dados:
        tabela.add_row(
            str(item["id"]),
            item["nome"],
            item["selecao"],
            f'R$ {item["valor"]:.2f}'
        )

    console = Console()
    console.print(tabela)