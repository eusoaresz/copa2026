import os
import psycopg

DB_CONFIG = {
	"host": "ep-damp-violet-acfqmr08-pooler.sa-east-1.aws.neon.tech",
	"dbname": "neondb",
	"user": "neondb_owner",
	"password": "npg_wjOtDH2ao6Qy",
	"port": "5432",
	"sslmode": "require",
	"channel_binding":  "require",
}

TABELA_APOSTAS = "apostas"

def conectar():
    return psycopg.connect(**DB_CONFIG)

def criar_tabelas():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS apostas (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(120) NOT NULL,
            selecao VARCHAR(120) NOT NULL,
            valor NUMERIC(10,2) NOT NULL CHECK (valor >= 10)
        )
    """)
    conn.commit()
    cur.close()
    conn.close()
