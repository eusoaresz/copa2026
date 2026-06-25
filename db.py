from decimal import Decimal

import psycopg
from psycopg.rows import dict_row

from config import DB_CONFIG, TABELA_APOSTAS


def obter_conexao():
    return psycopg.connect(**DB_CONFIG, row_factory=dict_row)


def inicializar_banco():
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"""
                CREATE TABLE IF NOT EXISTS {TABELA_APOSTAS} (
                    id SERIAL PRIMARY KEY,
                    nome VARCHAR(120) NOT NULL,
                    selecao VARCHAR(120) NOT NULL,
                    valor NUMERIC(10, 2) NOT NULL CHECK (valor >= 10)
                )
                """
            )
        conexao.commit()


def inserir_aposta(nome, selecao, valor):
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"INSERT INTO {TABELA_APOSTAS} (nome, selecao, valor) VALUES (%s, %s, %s)",
                (nome, selecao, Decimal(str(valor)))
            )
        conexao.commit()


def listar_apostas():
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"SELECT id, nome, selecao, valor FROM {TABELA_APOSTAS} ORDER BY nome"
            )
            return cursor.fetchall()


def buscar_aposta_por_id(aposta_id):
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"SELECT id, nome, selecao, valor FROM {TABELA_APOSTAS} WHERE id = %s",
                (aposta_id,)
            )
            return cursor.fetchone()


def atualizar_aposta(aposta_id, nome, selecao, valor):
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"""
                UPDATE {TABELA_APOSTAS}
                   SET nome = %s,
                       selecao = %s,
                       valor = %s
                 WHERE id = %s
                """,
                (nome, selecao, Decimal(str(valor)), aposta_id)
            )
            atualizado = cursor.rowcount
        conexao.commit()
    return atualizado > 0


def excluir_aposta(aposta_id):
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"DELETE FROM {TABELA_APOSTAS} WHERE id = %s",
                (aposta_id,)
            )
            excluido = cursor.rowcount
        conexao.commit()
    return excluido > 0


def total_apostado():
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"SELECT COALESCE(SUM(valor), 0) AS total FROM {TABELA_APOSTAS}"
            )
            resultado = cursor.fetchone()
            return resultado["total"]


def total_apostado_na_selecao(selecao):
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"""
                SELECT COALESCE(SUM(valor), 0) AS total
                  FROM {TABELA_APOSTAS}
                 WHERE LOWER(selecao) = LOWER(%s)
                """,
                (selecao,)
            )
            resultado = cursor.fetchone()
            return resultado["total"]


def buscar_vencedores(selecao):
    with obter_conexao() as conexao:
        with conexao.cursor() as cursor:
            cursor.execute(
                f"""
                SELECT id, nome, selecao, valor
                  FROM {TABELA_APOSTAS}
                 WHERE LOWER(selecao) = LOWER(%s)
                 ORDER BY nome
                """,
                (selecao,)
            )
            return cursor.fetchall()