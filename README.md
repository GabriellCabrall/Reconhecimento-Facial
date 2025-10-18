# Projeto de Reconhecimento Facial com Python e PostgreSQL

Este projeto é um sistema de reconhecimento facial em tempo real construído em Python. Ele permite cadastrar rostos de usuários, armazenando suas características em um banco de dados PostgreSQL, e posteriormente reconhecê-los através de uma webcam.

## Funcionalidades

* **Cadastro de Usuários**: Um script (`register.py`) que captura o rosto de um usuário pela webcam, gera uma codificação facial e a armazena no banco de dados associada a um nome.
* **Reconhecimento em Tempo Real**: O script principal (`main.py`) acessa a webcam, detecta rostos em tempo real, compara-os com os rostos cadastrados no banco de dados e exibe o nome da pessoa reconhecida na tela.
* **Integração com Banco de Dados**: Utiliza PostgreSQL para persistir os dados, com integração direta via `psycopg2`, sem o uso de ORMs.

## Tecnologias Utilizadas

* **Python 3**
* **OpenCV (`opencv-python`)**: Para captura e processamento de vídeo da webcam.
* **Face Recognition (`face_recognition`)**: Biblioteca para detecção de rostos e geração de codificações faciais (baseada no `dlib`).
* **PostgreSQL**: Banco de dados para armazenar os nomes e as codificações faciais.
* **Psycopg2 (`psycopg2-binary`)**: Driver Python para conexão com o PostgreSQL.
* **DotEnv (`python-dotenv`)**: Para gerenciamento de variáveis de ambiente (credenciais do DB).

## Instalação

### Pré-requisitos

* Python 3.8+
* Um servidor PostgreSQL em execução.
* (Apenas Windows) Build Tools for Visual Studio (com C++) e `cmake`.

### Passos

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/projeto-reconhecimento-facial.git](https://github.com/seu-usuario/projeto-reconhecimento-facial.git)
    cd projeto-reconhecimento-facial
    ```

2.  **Crie um ambiente virtual:**
    ```bash
    python -m venv venv
    ```
    * No Windows: `.\venv\Scripts\activate`
    * No Linux/Mac: `source venv/bin/activate`

3.  **Instale as dependências:**

    * **Atenção (Usuários Windows):** A instalação do `dlib` (dependência do `face_recognition`) pode falhar. Instale o `cmake` e o `dlib` manualmente primeiro, antes de instalar o restante:
        ```bash
        pip install cmake
        pip install dlib
        ```

    * **Instale o restante:**
        ```bash
        pip install -r requirements.txt
        ```

4.  **Configure o Banco de Dados:**
    * Crie um banco de dados no seu PostgreSQL (ex: `reconhecimento_facial`).
    * Renomeie o arquivo `.env.example` para `.env`.
    * Edite o arquivo `.env` com suas credenciais do PostgreSQL:
        ```
        DB_HOST=localhost
        DB_PORT=5432
        DB_NAME=reconhecimento_facial
        DB_USER=seu_usuario_postgres
        DB_PASS=sua_senha_postgres
        ```

5.  **Inicialize o Banco de Dados:**
    Execute o script `database.py` uma vez para criar a tabela `known_faces`:
    ```bash
    python database.py
    ```
    (Você deve ver a mensagem "Tabela 'known_faces' verificada/criada com sucesso.")

## Como Usar

### 1. Cadastrar um Novo Rosto

Execute o script `register.py`:

```bash
python register.py
```

* O script pedirá seu nome no terminal.
* Uma janela da webcam será aberta.
* Posicione seu rosto claramente na câmera.
* Pressione a tecla **'c'** para capturar e salvar seu rosto.
* Pressione **'q'** para sair.

### 2. Iniciar o Reconhecimento

Execute o script `main.py`:

```bash
python main.py
```

* A webcam será ativada.
* O sistema irá desenhar caixas ao redor dos rostos detectados.
* Se um rosto for reconhecido (corresponder a um cadastro no DB), seu nome será exibido.
* Rostos não cadastrados serão rotulados como "Desconhecido".
* Pressione **'q'** para fechar a janela e encerrar o programa.
