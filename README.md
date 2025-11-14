# PDFConverse 💬📄

A Python application that allows you to have intelligent conversations with your PDF documents using AI language models and vector databases.

## Features

- 📄 Load and process PDF documents
- 🔍 Semantic search through document content
- 💬 Interactive chat interface
- 🎯 Get relevant answers with page number references
- 🚀 Powered by AI language models and vector databases

## Prerequisites

- Python 3.8 or higher
- Docker and Docker Compose
- API access to a language model provider (Azure OpenAI, OpenAI, etc.)

## Project Structure

```
PDFconverse/
├── .env                    # Your API credentials (not tracked by git)
├── .env.example            # Template for environment variables
├── .gitignore              # Files to ignore in git
├── README.md               # This file
├── requirements.txt        # Python dependencies
├── docker-compose.yml      # Qdrant database setup
│
├── src/                    # Source code
│   ├── __init__.py
│   ├── chat.py            # Main chat interface
│   └── index.py           # PDF indexing script
│
└── data/                   # Data directory
    └── pdfs/              # Place your PDF files here
        └── .gitkeep
```

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/devanshuuu-git/PDFconverse.git
cd PDFconverse
```

### 2. Create a virtual environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API credentials
```

Configure your `.env` with your language model provider credentials. Example for Azure OpenAI:
```
AZURE_OPENAI_API_KEY=your_actual_api_key
AZURE_API_VERSION=2024-02-15-preview
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_MODEL_NAME1=gpt-4
```

### 5. Start the vector database
```bash
docker-compose up -d
```

Verify the database is running:
```bash
# Check if container is up
docker ps

# You should see the vector database running on port 6333
```

## Usage

### Step 1: Add Your PDF

Place your PDF file in the `data/pdfs/` folder:
```bash
# Example
cp /path/to/your/document.pdf data/pdfs/
```

Update the PDF filename in `src/index.py` (line 18):
```python
pdf_path = Path(__file__).parent.parent/"data"/"pdfs"/"your_document.pdf"
```

### Step 2: Index Your PDF

Run the indexing script to process and store your PDF:
```bash
python src/index.py
```

You should see: `Indexing of documents done...`

### Step 3: Chat with Your PDF

Start the chat interface:
```bash
python src/chat.py
```

Example interaction:
```
Enter your query: What is Node.js?
🤖: Node.js is a JavaScript runtime built on Chrome's V8 engine...
    You can find more details on page 5.
```

## How It Works

1. **Document Loading**: `index.py` loads your PDF and splits it into manageable chunks
2. **Embedding Creation**: Each chunk is converted into vector embeddings using a language model
3. **Vector Storage**: Embeddings are stored in a vector database for fast similarity search
4. **Query Processing**: When you ask a question, `chat.py`:
   - Converts your query to an embedding
   - Finds the most relevant document chunks
   - Sends context to the language model
   - Returns an answer with page references



## Technologies Used

- **LangChain**: Document processing and text splitting
- **Language Model Provider**: Text embeddings and chat completions (configurable)
- **Vector Database**: Semantic search and storage (Qdrant by default)
- **PyPDF**: PDF document loading
- **Docker**: Containerized database deployment

## Troubleshooting

### Vector Database Connection Error
```
Error: Could not connect to vector database
```
**Solution**: Make sure Docker is running and the database container is up
```bash
docker-compose up -d
docker ps  # Check if container is running
```

### API Authentication Error
```
Error: Unauthorized
```
**Solution**: 
- Verify your API key in `.env`
- Check your API endpoint URL
- Ensure your deployment/model names match



### Module Import Errors
```
ModuleNotFoundError: No module named 'langchain_openai'
```
**Solution**:
```bash
# Make sure virtual environment is activated
pip install -r requirements.txt
```



## License

MIT License - feel free to use this project for learning and development!



## Future Enhancements

- [ ] Web UI using Streamlit or Gradio
- [ ] Support for multiple document formats (DOCX, TXT, etc.)
- [ ] Chat history persistence
- [ ] Multi-language support
- [ ] Export conversation to PDF

## Contact

Devanshu Garg

Project Link: [https://github.com/devanshuuu-git/PDFconverse](https://github.com/devanshuuu-git/PDFconverse)

---

⭐ If you find this project helpful, please give it a star on GitHub!