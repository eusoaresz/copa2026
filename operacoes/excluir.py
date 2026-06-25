from rich import print

from db import excluir_aposta

def excluir():
    id = input("ID da seleção: ")

    if excluir_aposta(id):
        print("[green]Registro excluído![/green]")
    else:
        print("[red]Erro ao excluir[/red]")