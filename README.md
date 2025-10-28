# RAG Chat Assistant - Sistema de Perguntas e Respostas com IA

Sistema de **Retrieval-Augmented Generation (RAG)** que combina busca semântica com geração de linguagem natural para responder perguntas baseadas em documentos personalizados.

## Visão Geral

Esta aplicação implementa um pipeline completo de RAG:

```
Documentos ’ Indexação ’ Embeddings ’ Recuperação ’ Augmentação ’ Geração ’ Resposta
```

O sistema é capaz de processar documentos em múltiplos formatos, criar embeddings semânticos, armazená-los em um banco de dados vetorial e usar essa base de conhecimento para gerar respostas contextualizadas através de um LLM.

## Tecnologias Principais

- **ChromaDB**: Banco de dados vetorial para armazenamento e busca de embeddings
- **Sentence-Transformers**: Geração de embeddings semânticos (`paraphrase-multilingual-MiniLM-L12-v2`)
- **Google Gemini API**: LLM para geração de respostas (`gemini-2.5-flash`)
- **Streamlit**: Interface web interativa
- **MarkItDown**: Conversão de documentos (PDF, DOCX, imagens, etc.)
- **OpenAI API**: Processamento de imagens

## Estrutura do Projeto

```
C:\app\01RAG/
   semantic_encoder.py      # Indexação - Cria o banco de dados vetorial
   retriever.py             # Busca semântica no banco vetorial
   augmentation.py          # Combinação de contexto e prompt
   generation.py            # Geração de respostas via LLM
   chunks.py                # Divisão inteligente de texto
   read_files.py            # Leitura e conversão de documentos
   app.py                   # Interface web Streamlit
   main.py                  # Script de inicialização
   main_busca.py            # Interface CLI para testes
   chroma_db/               # Banco de dados vetorial (persistente)
   markdown/                # Cache de documentos convertidos
   docs/                    # Documentos fonte
   .env                     # Chaves de API
```

## Instalação

### Pré-requisitos

- Python 3.x
- Chave de API do Google Gemini
- Chave de API da OpenAI (para processamento de imagens)

### Configuração

1. Crie e ative o ambiente virtual:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente no arquivo `.env`:
```env
GEMINI_API_KEY=sua_chave_api_gemini
OPENAI_API_KEY=sua_chave_api_openai
```

## Uso

### 1. Indexação de Documentos (Fase Offline)

Coloque seus documentos na pasta `docs/` e execute:

```bash
python semantic_encoder.py
```

Este processo:
- Converte documentos para markdown
- Divide o texto em chunks com sobreposição
- Gera embeddings semânticos
- Armazena no ChromaDB

**Formatos suportados**: PDF, DOCX, XLS, PPT, CSV, TXT, JSON, XML, HTML, imagens (JPG, PNG, etc.)

### 2. Executar a Aplicação (Fase Online)

#### Interface Web (Recomendado)
```bash
streamlit run app.py
```

Acesse `http://localhost:8501` no navegador para usar o chat interativo.

#### Interface CLI (Testes)
```bash
python main_busca.py
```

## Funcionalidades

### Processamento de Documentos
- Conversão automática de múltiplos formatos para markdown
- Processamento de imagens via OpenAI Vision API
- Suporte recursivo para pastas

### Chunking Inteligente
- Tamanho configurável de chunk (padrão: 5000 caracteres)
- Sobreposição para preservar contexto (padrão: 500 caracteres)
- Detecção inteligente de limites: parágrafos ’ sentenças ’ palavras

### Busca Semântica
- Similaridade vetorial no ChromaDB
- Top-k resultados configuráveis (padrão: 10)
- Modelo multilíngue de embeddings (384 dimensões)

### Interface Web Interativa
- Chat em tempo real
- Histórico de conversação
- Cache de recursos para performance
- Suporte a markdown nas respostas

## Configurações

Parâmetros principais (modificáveis nos arquivos):

- **Chunk Size**: 5000 caracteres (`semantic_encoder.py`)
- **Chunk Overlap**: 500 caracteres (`semantic_encoder.py`)
- **Resultados de Busca**: 10 chunks (`retriever.py`)
- **Modelo de Embedding**: `paraphrase-multilingual-MiniLM-L12-v2`
- **Modelo LLM**: `gemini-2.5-flash`
- **Caminho do DB**: `./chroma_db/`

## Fluxo de Dados

```
Pergunta do Usuário
    “
[Retriever] - Busca chunks similares no DB vetorial
    “
Chunks Recuperados (top-k)
    “
[Augmentation] - Combina pergunta + chunks em prompt estruturado
    “
Prompt Aumentado
    “
[Generation] - Envia para Google Gemini API
    “
Resposta do LLM
    “
Exibição no Chat + Histórico
```

## Adicionando Novos Documentos

1. Adicione os documentos na pasta `docs/`
2. Execute a reindexação:
   ```bash
   python semantic_encoder.py
   ```
3. Inicie a aplicação:
   ```bash
   streamlit run app.py
   ```

O sistema processará automaticamente os novos documentos.

## Arquitetura

O projeto segue padrões de design modulares:

- **Adapter Pattern**: Abstração do provedor LLM em `generation.py`
- **Separation of Concerns**: Cada módulo gerencia uma fase do pipeline RAG
- **Caching Strategy**: Otimização de performance com cache do Streamlit
- **Factory-like Initialization**: Configuração centralizada da indexação

## Base de Conhecimento

A aplicação está configurada para responder perguntas sobre:
- Sistemas de detecção de drones
- Datasets sintéticos para UAVs
- Arquiteturas YOLO para detecção
- Detecção de objetos em vídeo
- Imageamento térmico para drones
- Visão computacional para aplicações aéreas

## Dependências Principais

```
chromadb>=0.4.0
sentence-transformers>=2.2.0
markitdown
openai
streamlit
google-genai
python-dotenv
```

## Licença

Este é um projeto educacional demonstrando práticas de implementação de sistemas RAG.
