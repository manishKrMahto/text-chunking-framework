# 📝 Text Chunking & Embedding Framework

This project demonstrates **multiple text chunking strategies** using [LangChain](https://www.langchain.com/) text splitters and embeddings.
It is flexible, **easy to extend**, and allows you to experiment with different chunking approaches, chunk sizes, overlaps, and embedding models for optimal results.

---

## 📂 Project Structure

```
.
├── main.py          # Main script with chunking strategies
├── requirements.txt # Required dependencies
├── dummy.txt        # Sample input text/code for testing
└── README.md        # Project documentation
```

---

## ⚡ Features

* ✅ **Multiple chunking strategies**

  * Python code (`RecursiveCharacterTextSplitter` with language-awareness)
  * PDF / long documents (`RecursiveCharacterTextSplitter` with large chunks & overlap)
  * Web / HTML text (`CharacterTextSplitter` with paragraph splitting)
  * Semantic-based (`SemanticChunker` with embeddings)
  * Generic fallback splitter

* ✅ **Easy to add/remove strategies** – simply extend `get_text_splitter()` in `main.py`.

* ✅ **Fine-tuning options**

  * Adjust `chunk_size` and `chunk_overlap` for each splitter.
  * Swap in different embedding models (OpenAI / HuggingFace).

* ✅ **Test with any text/code**

  * Place your text/code inside `dummy.txt` and run the script.

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/manishKrMahto/text-chunking-framework.git
cd text-chunking-framework
```

2. Create a virtual environment (recommended):

```bash
python -m venv .venv
source .venv/bin/activate   # On Linux/Mac
.venv\Scripts\activate      # On Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 📑 Usage

### 1. Add API Key (Optional for SemanticChunker with OpenAI)

Open `main.py` and paste your API key:

```python
os.environ['OPENAI_KEY'] = "paste your api key here"
```

> For HuggingFace embeddings, no API key is required.

---

### 2. Prepare Input

Edit `dummy.txt` and paste any text, code, or article you want to test.

Example `dummy.txt`:

```python
def hello():
    print("Hello World")

def add(x, y):
    return x + y
```

---

### 3. Run the Script

```bash
python main.py
```

---

### 4. Select Chunking Strategy

Inside `main.py`, change:

```python
source_type = "pdf"   # try "python", "pdf", "web", "semantic"
```

* `python` → Language-aware splitting for source code
* `pdf` → Large text splitting with overlap (books, reports)
* `web` → Paragraph-based splitting for web content
* `semantic` → Semantic-based splitting using embeddings
* Any other value → Generic splitter

---

## 📊 Example Output

```
Using splitter: <class 'langchain_text_splitters.character.RecursiveCharacterTextSplitter'>

Chunks:
--- Chunk 1 ---
def hello():
    print("Hello World")

--- Chunk 2 ---
def add(x, y):
    return x + y
```

---

## 🛠️ Customization

* **Modify chunk size & overlap** directly in `main.py`:

```python
chunk_size=1000
chunk_overlap=200
```

* **Switch embedding models**:

```python
HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
```

or uncomment OpenAI embeddings:

```python
# from langchain_openai.embeddings import OpenAIEmbeddings
```

---

## 📦 requirements.txt

Example dependencies:

```
langchain
langchain-experimental
langchain-community
sentence-transformers
```

---

## 🧪 dummy.txt

This file is for testing. Replace its contents with any **text, code, or article** you want to chunk.

---

## 🚀 Next Steps

* Add support for **document loaders** (PDF, HTML, DOCX).
* Integrate **vector databases** (FAISS, Pinecone, Weaviate).
* Build **retrieval-augmented generation (RAG)** workflows with LLMs.
