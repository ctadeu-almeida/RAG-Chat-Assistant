from sentence_transformers import SentenceTransformer
import torch # Adiciona importação da biblioteca PyTorch, usada internamente pelo SentenceTransformer

# Inicializa o modelo multilingue
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

# Exemplo de textos
sentencas = [
"RAG combina busca e geração.",
"Os embeddings representam o significado de frases.",
"ChromaDB é um banco de dados vetorial.",
]

# Geração dos embeddings
vetores = model.encode(sentencas)

# Imprime o formato do vetor: (número de sentenças, dimensões)
print(vetores.shape)