from rich.console import Console
from rich.table import Table

from db import buscar_vencedores, total_apostado, total_apostado_na_selecao


def simular_resultado():
    console = Console()
    campea = input("Nome da seleção campeã: ").strip()

    if not campea:
        console.print("[bold red]Informe o nome da seleção campeã.[/bold red]")
        return

    vencedores = buscar_vencedores(campea)

    if not vencedores:
        console.print("[yellow]Nenhum vencedor encontrado para essa seleção.[/yellow]")
        return

    total_pot = total_apostado()
    total_vencedores = total_apostado_na_selecao(campea)

    if total_vencedores <= 0:
        console.print("[red]Não foi possível calcular os vencedores.[/red]")
        return

    tabela = Table(title=f"Vencedores - {campea}")
    tabela.add_column("Nome")
    tabela.add_column("Seleção")
    tabela.add_column("Aposta")
    tabela.add_column("Valor a receber")

    for vencedor in vencedores:
        valor_receber = float(total_pot) * float(vencedor["valor"]) / float(total_vencedores)
        tabela.add_row(
            vencedor["nome"],
            vencedor["selecao"],
            f'R$ {vencedor["valor"]:.2f}',
            f'R$ {valor_receber:.2f}'
        )

    console.print(f"[bold]Total apostado no sistema:[/bold] R$ {float(total_pot):.2f}")
    console.print(tabela)