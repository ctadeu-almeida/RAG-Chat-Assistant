Fluxo para Adicionar Novos Documentos

Adicionar Arquivos Brutos: Coloque os novos documentos (PDFs, DOCX, etc.) na pasta docs.


Executar a Indexação (Offline): Você precisa rodar o script responsável por construir a base vetorial, que é o semantic_encoder.py.

Comando: python semantic_encoder.py


Ação: Este script lê todos os arquivos na pasta docs , cria os chunks , gera os embeddings , e insere os dados na coleção do ChromaDB. Se a coleção já existir, ele a deleta e recria (por padrão).





Executar a Aplicação RAG (Online): Somente após a indexação ter sido concluída com sucesso, você executa o aplicativo Streamlit.

Comando: streamlit run app.py


Ação: O app.py instancia o Retriever , que se conecta ao chroma_db  e usa os novos embeddings para responder às perguntas do usuário.


Em resumo, a indexação (passo 2) é uma etapa separada e obrigatória para que o conhecimento seja atualizado no RAG.