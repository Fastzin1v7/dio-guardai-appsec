"""Busca defensiva demonstrativa; não é um serviço de autenticação."""
import sqlite3

def buscar_usuario(conexao: sqlite3.Connection, nome: str):
    cursor = conexao.execute(
        "SELECT id, nome FROM usuarios WHERE nome = ?",
        (nome,),
    )
    return cursor.fetchone()
