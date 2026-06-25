from rich.console import Console
from rich.panel import Panel

from operacoes.incluir import incluir
from operacoes.listar import listar
from operacoes.alterar import alterar
from operacoes.excluir import excluir
from operacoes.simular import simular_resultado
from db import inicializar_banco

console = Console()

inicializar_banco()

menu = ("""
1. Incluir Aposta
2. Listar Apostas
3. Alterar Aposta
4. Excluir Aposta
5. Simular Resultado
6. Finalizar
""")

while True:
    console.clear()
    console.print(Panel.fit(menu, title="Menu Principal"))

    try:
        opcao = int(input("Opção: "))
    except ValueError:
        console.print("[bold red]Informe um número válido.[/bold red]")
        input("\nPressione Enter para continuar...")
        continue

    if opcao == 1:
        incluir()
    elif opcao == 2:
        listar()
    elif opcao == 3:
        alterar()
    elif opcao == 4:
        excluir()
    elif opcao == 5:
        simular_resultado()
    elif opcao == 6:
        console.print("[bold cyan]Fim do Programa[/bold cyan]")
        break
    else:
        console.print("[bold red]Opção inválida[/bold red]")

    input("\nPressione Enter para continuar...")