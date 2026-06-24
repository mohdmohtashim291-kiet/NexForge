from pdf_extractor import extract_text, clean_text
from tag_generator import generate_tags
from embeddings import create_embedding
from vector_store import store_document
from search import search_documents



pdf_path = "sample.pdf"


# 1. Extract PDF text

text = extract_text(pdf_path)

cleaned_text = clean_text(text)


print("\nExtracted Text:")
print(cleaned_text[:500])



# 2. Generate Tags

tags = generate_tags(cleaned_text)


print("\nGenerated Tags:")
print(tags)



# 3. Create Embedding

embedding = create_embedding(cleaned_text)



# 4. Store in ChromaDB

store_document(
    "sample.pdf",
    cleaned_text,
    embedding,
    tags
)


print("\nDocument stored successfully")



# 5. Search Similar Documents

result = search_documents(
    "authentication security"
)


print("\nSearch Result:")
print(result)