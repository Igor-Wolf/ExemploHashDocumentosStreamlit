import streamlit as st
import sqlite3
import hashlib


# Função para caldular o hash

def calcula_hash(file):
    file.seek(0)
    data = file.read()
    file.seek(0)
    return hashlib.md5(data).hexdigest()

# Função para criar a tabela

def create_table():
    conn = sqlite3.connect('contratos.db')
    cursor = conn.cursor()
    cursor.execute("""
CREATE TABLE IF NOT EXISTS arquivos (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE, hash TEXT)""")
    conn.commit()
    conn.close()


# Função para inserir o rquivo na tabela

def insert_file(name, hash):
    conn = sqlite3.connect('contratos.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO arquivos (name, hash) VALUES (?, ?)", (name, hash))
    conn.commit()
    conn.close()


# Função para verificar se o arquivo já foi inserido
def check_file(name):
    conn =sqlite3.connect('contratos.db')
    cursor = conn.cursor()
    cursor.execute("SELECT hash FROM arquivos WHERE name = ?" , (name, ))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None



create_table()

st.title('Verificador de Contratos')

uploaded_file = st.file_uploader("Escolha um arquivo", type=["txt", "csv", "xlsx", "json"])

if uploaded_file is not None:
    file_name = uploaded_file.name
    st.success(f'Nome do contrato:{file_name}')

    #calcula hash do arquivo 

    hash = calcula_hash(uploaded_file)
    st.success(f'Hash do contrato: {hash}')

    hash_in_db = check_file(file_name)

    # Se o arquivo já foi inserido , verifica se o hash é igual

    if hash_in_db:
        if hash == hash_in_db:
            st.success('Este contrato já foi inserido e está íntegro')
        else:
            st.error("""O contrato já existe no banco de dados, mas é diferente do arquivo enviado.
                     """)
    else:
        insert_file(file_name, hash)
        st.success('Contrato inserido con sucesso')
