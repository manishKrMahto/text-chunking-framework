from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter, Language
from langchain_experimental.text_splitter import SemanticChunker
# from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
import os 

# paste openai key here
os.environ['OPENAI_KEY'] = "paste your api key here"

def get_text_splitter(source_type: str):
    # Pick splitter and parameters based on content type
    if source_type == "python":
        # Code: use language-aware recursive splitter (small chunks, no overlap)
        return RecursiveCharacterTextSplitter.from_language(
            language=Language.PYTHON,
            chunk_size=400,    # smaller chunks to avoid splitting functions
            chunk_overlap=50
        )
    elif source_type == "pdf":
        # Long text (e.g. books): hierarchical splitting by paragraphs
        return RecursiveCharacterTextSplitter(
            chunk_size=1000,   # large chunks (e.g. ~800-1000 tokens) for paragraphs
            chunk_overlap=200  # ~20% overlap to carry context
        )
    elif source_type == "web":
        # Web content (e.g. HTML): split on blank lines (paragraphs)
        return CharacterTextSplitter(
            separator="\n\n",
            chunk_size=800,
            chunk_overlap=100
        )
    elif source_type == "semantic":
        # Semantic splitting with embeddings (LangChain SemanticChunker)
        return SemanticChunker(
            # OpenAIEmbeddings(),
            HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2"),
            breakpoint_threshold_type="percentile",
            breakpoint_threshold_amount=95.0
            )
    else:
        # Fallback: generic text splitter
        return CharacterTextSplitter(chunk_size=500, chunk_overlap=50)


if __name__ == "__main__":
    # Example usage
    source_type = "python"   # try "python" "pdf", "web", "semantic", etc.
    splitter = get_text_splitter(source_type)

    print(f"Using splitter: {type(splitter)}")

    # Sample text for testing
    f = open("dummy.txt", 'rt', encoding="utf-8")
    sample_text = f.read()
    f.close()
    
#     sample_text = """
# def foo():
#     print("Hello world")

# def bar(x, y):
#     return x + y
# """

    # Perform splitting
    docs = splitter.split_text(sample_text)

    print("Chunks:")
    for i, chunk in enumerate(docs, 1):
        print(f"--- Chunk {i} ---")
        print(chunk)