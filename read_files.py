import os
# Adicionado para carregar a chave de API do arquivo .env
from dotenv import load_dotenv 
from markitdown import MarkItDown

# Carrega as variáveis de ambiente, incluindo GEMINI_API_KEY
load_dotenv()

class ReadFiles:
    def __init__(self):
        pass
    
    def docs_to_markdown(self, dir_path):
        
        docs = self.read_dir(dir_path)

        for file in docs:
            
            file_path = os.path.join(dir_path, file)
        
            # Determina a extensão do arquivo (e.g., pdf, docx, jpg)
            extension = file.split('.')[-1] 
            
            md = None # Inicializa md fora do if
            
            # Processamento para arquivos de texto e documentos (como no livro)
            if extension == 'pdf' or \
            extension == 'doc' or \
            extension == 'docx' or \
            extension == "xls" or \
            extension == "xlsx" or \
            extension == "ppt" or \
            extension == "pptx" or \
            extension == "csv" or \
            extension == "txt" or \
            extension == "json" or \
            extension == "xml" or \
            extension == "html" or \
            extension == "htm" or \
            extension == "yaml": 
                
                md = MarkItDown(enable_plugins=True)
                
            # Processamento para arquivos de imagem
            elif extension == 'jpg' or \
                extension == 'png' or \
                extension == 'jpeg' or \
                extension == 'gif' or \
                extension == 'bmp' or \
                extension == 'webp' or \
                extension == 'svg' or \
                extension == 'tiff' or \
                extension == 'ico':
                
                # Importação do cliente OpenAI. 
                # Ele deve usar a API KEY injetada via variável de ambiente (padrão)
                from openai import OpenAI
                # CORREÇÃO: Removida a chave vazada. A chave é lida da variável de ambiente.
                client = OpenAI() # client = OpenAI() é a forma correta do livro para o MarkItDown 

                md = MarkItDown(llm_client=client,
                                llm_model="gpt-5-mini",
                                llm_prompt="""Em 3 parágrafos, 
                                descreva a imagem detalhadamente em 
                                pt-br""",
                                enable_plugins=True)
            
            # Garante que 'md' foi criado antes de chamar 'convert'
            if md is None:
                print(f"ATENÇÃO: Arquivo {file} com extensão .{extension} ignorado (tipo desconhecido).")
                continue # Pula para o próximo arquivo se a extensão não for suportada
                
            result = md.convert(file_path) # Converte o arquivo [cite: 555]
            
            # Remove apenas a última extensão (após o último ponto) [cite: 556]
            filename_without_ext = os.path.splitext(file)[0]
            md_path = os.path.join("markdown", filename_without_ext + ".md")
            
            # se não existir a pasta markdown, crie [cite: 557]
            if not os.path.exists("markdown"):
                os.makedirs("markdown")
            
            # Salva o resultado em formato markdown [cite: 557]
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(result.text_content)            
            
        # LER TODO O CONTEUDO DA PASTA MARKDOWN E RETORNAR UM STRING COM O CONTEUDO [cite: 558]
        md_content = ""
        
        for file in os.listdir("markdown"):
            # Ignora pastas (no caso de arquivos ocultos)
            if os.path.isdir(os.path.join("markdown", file)):
                continue

            with open(os.path.join("markdown", file), "r", encoding="utf-8") as f:
                md_content += f.read()
        
        return md_content
    
    def read_dir(self, dir_path):
        
        # Omitido para o fluxo. Apenas lista os arquivos.
        if not os.path.exists(dir_path):
             print(f"Erro: O diretório de documentos '{dir_path}' não foi encontrado.")
             return []

        files = os.listdir(dir_path)
        # Filtra apenas arquivos, ignorando pastas
        files = [f for f in files if os.path.isfile(os.path.join(dir_path, f))]

        return files

# =================================================================
# BLOC DE EXECUÇÃO PRINCIPAL (CORREÇÃO ESSENCIAL)
# =================================================================
if __name__ == "__main__":
    
    # 1. Crie uma instância da classe
    reader = ReadFiles()
    
    # 2. Defina o diretório dos documentos
    # É ESSENCIAL que a pasta 'docs' exista e contenha arquivos.
    docs_directory = "docs" 
    
    print(f"Iniciando leitura e conversão dos documentos na pasta: '{docs_directory}'")
    
    # 3. Chame o método principal
    try:
        content = reader.docs_to_markdown(docs_directory)
        
        if content:
            print("\n--- Processamento Concluído ---")
            # Imprime os primeiros 500 caracteres para verificação
            print(content[:500] + "..." if len(content) > 500 else content) 
            print("\nVerifique a pasta 'markdown' para os arquivos convertidos.")
        else:
            print("\nNenhum conteúdo foi gerado ou a pasta de documentos está vazia.")
            
    except Exception as e:
        print(f"\nOcorreu um erro durante a execução: {e}")
        # Se for um erro de API, pode ser um problema de chave ou modelo.
        if "API" in str(e) or "client" in str(e):
             print("\nVerifique se a chave API está correta e se a biblioteca 'markitdown' e 'openai' estão instaladas.")