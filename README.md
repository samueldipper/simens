# AI News Assistant - POC

A Proof of Concept (POC) system to help Siemens Energy employees stay updated on AI news efficiently using Retrieval-Augmented Generation (RAG).

## 🎯 Project Overview

This POC addresses the challenge of information overload in AI news by providing:
- **Quick answers** to questions about AI topics
- **Source attribution** pointing to original news articles
- **Related news recommendations** based on current interests
- **Semantic search** across AI news content

## 🏗️ Architecture

### Pattern Used: RAG (Retrieval-Augmented Generation)

The system uses RAG to combine:
1. **Retrieval**: Semantic search over AI news using vector embeddings
2. **Augmentation**: Enriching LLM prompts with relevant context
3. **Generation**: LLM generates accurate answers with source attribution

### Tech Stack

- **Backend**: FastAPI (Python)
- **Vector Database**: ChromaDB (local, persistent)
- **Embeddings**: OpenAI text-embedding-3-small
- **LLM**: OpenAI GPT-3.5-turbo / GPT-4
- **Data Processing**: BeautifulSoup4, LangChain

## 📁 Project Structure

```
siemens/
├── data/                           # AI news HTML files (AlphaSignal)
├── src/
│   ├── api/                        # FastAPI application
│   ├── ingestion/                  # HTML parsing & data loading
│   ├── processing/                 # Chunking & embedding generation
│   ├── retrieval/                  # Vector search & retrieval
│   ├── generation/                 # LLM integration & answer generation
│   ├── config.py                   # Configuration management
│   └── models.py                   # Pydantic models
├── docs/                           # Architecture & design documentation
├── tests/                          # Unit & integration tests
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
└── README.md                       # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- OpenAI API key

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd siemens
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

5. **Ingest data** (to be implemented)
```bash
python -m src.scripts.ingest_data
```

6. **Run the API**
```bash
uvicorn src.api.main:app --reload
```

7. **Access the API**
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

## 📡 API Endpoints

### `POST /query`
Ask questions about AI news

**Request:**
```json
{
  "question": "What were the top news on AI in the last week?",
  "top_k": 5
}
```

**Response:**
```json
{
  "answer": "Based on recent AI news...",
  "sources": [...],
  "related_news": [...]
}
```

### `GET /health`
Check system health and indexed documents count

### `POST /ingest`
Manually trigger data ingestion (POC only)

## 🔍 Example Questions

- "What were the top news on AI in the last week?"
- "We want to learn more about Multi-Head Latent Attention, is there any source available?"
- "What are the latest developments in reasoning models?"
- "Tell me about Google's recent AI announcements"

## 📊 POC vs Production

### POC Scope (Current)
✅ Manual data upload  
✅ Local vector database  
✅ Single-user access  
✅ No authentication  
✅ Basic API endpoints  

### Production Requirements (Future)
- Automated data ingestion from email/RSS
- AWS deployment (Lambda, API Gateway, OpenSearch)
- Multi-user support with authentication
- Handling proprietary internal documents
- Data encryption for sensitive information
- Monitoring and logging
- Automated updates and re-indexing

## 📚 Documentation

See the `docs/` folder for detailed documentation:
- Architecture design
- Design decisions
- AWS production architecture
- Evaluation methodology

## 🧪 Testing

```bash
pytest tests/
```

## 📝 License

Internal Siemens Energy POC - Not for public distribution

## 👥 Contact

For questions about this POC, contact: [Your Name/Team]

