import os
import psycopg2
import json
from dotenv import load_dotenv

# Carrega as variáveis de ambiente
load_dotenv()

def get_db_connection():
    """Cria e retorna uma nova conexão com o banco de dados."""
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT'),
            database=os.getenv('DB_NAME'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASS')
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"Erro ao conectar ao PostgreSQL: {e}")
        return None
    
def init_db():
    """Cria a tabela de rostos conhecidos se ela não existir."""
    conn = get_db_connection()
    if conn is None:
        print("Não foi possível conectar ao DB para inicializar.")
        return

    try:
        # 'with' garante que o cursor e a conexão sejam fechados
        with conn.cursor() as cur:
            # JSONB é o tipo de dado perfeito para armazenar a lista de 128 floats
            cur.execute("""
                CREATE TABLE IF NOT EXISTS known_faces (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    encoding JSONB NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            conn.commit() # Salva as alterações
        print("Tabela 'known_faces' verificada/criada com sucesso.")
    except psycopg2.Error as e:
        print(f"Erro ao inicializar o banco de dados: {e}")
        conn.rollback() # Desfaz a transação em caso de erro
    finally:
        if conn:
            conn.close()

def add_known_face(name, encoding_list):
    """Adiciona um novo rosto e sua codificação ao banco de dados."""
    conn = get_db_connection()
    if conn is None: return False
    
    # Converte a lista para uma string JSON antes de enviar ao DB
    encoding_json = json.dumps(encoding_list)

    try:
        with conn.cursor() as cur:
            # Usa %s como placeholders para segurança (evita SQL Injection)
            cur.execute(
                "INSERT INTO known_faces (name, encoding) VALUES (%s, %s)",
                (name, encoding_json)
            )
            conn.commit()
        print(f"Usuário '{name}' cadastrado no banco de dados.")
        return True
    except psycopg2.Error as e:
        print(f"Erro ao adicionar rosto: {e}")
        conn.rollback()
        return False
    finally:
        if conn:
            conn.close()

def get_all_known_faces():
    """Busca todos os rostos e codificações do banco de dados."""
    conn = get_db_connection()
    if conn is None: return [], []

    known_encodings = []
    known_names = []

    try:
        with conn.cursor() as cur:
            cur.execute("SELECT name, encoding FROM known_faces ORDER BY name")
            rows = cur.fetchall() # Pega todos os resultados
            
            for row in rows:
                name = row[0]
                # O psycopg2 já converte o JSONB de volta para uma lista Python
                encoding_list = row[1] 
                
                known_names.append(name)
                known_encodings.append(encoding_list)
                
        print(f"Carregados {len(known_names)} rostos do banco de dados.")
        return known_encodings, known_names
        
    except psycopg2.Error as e:
        print(f"Erro ao buscar rostos: {e}")
        return [], []
    finally:
        if conn:
            conn.close()

# --- Bloco de execução ---
# Se você executar 'python database.py' diretamente no terminal,
# ele vai rodar o código abaixo.
if __name__ == '__main__':
    print("Inicializando o banco de dados...")
    init_db()