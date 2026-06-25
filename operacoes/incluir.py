from rich import print

from db import inserir_aposta

def incluir():
    print("\n[bold green]Inclusão de Aposta[/bold green]")

    nome = input("Nome...............: ").strip()
    selecao = input("Seleção............: ").strip()

    while True:
        try:
            valor = float(input("Valor mínimo (R$ 10): R$ ").replace(",", "."))
        except ValueError:
            print("[red]Informe um valor numérico válido.[/red]")
            continue

        if valor < 10:
            print("[red]O valor mínimo da aposta é R$ 10.[/red]")
            continue

        break

    inserir_aposta(nome, selecao, valor)
    print("[green]Aposta cadastrada com sucesso![/green]")