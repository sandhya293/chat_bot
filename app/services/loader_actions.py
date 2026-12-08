from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from app.utils.constant import TYPE_OF_DOCUMENTS
from app.services.chat import chat_create
from app.schemas.schemas import ChatCreate
from sqlalchemy.orm import session
from ragas import evaluate, EvaluationDataset
from ragas.metrics.collections import Faithfulness, AnswerRelevancy

data = [
    {
        "user_input"
    }
]

def load_document(file_path, file_type: str):  
    type_of_document = TYPE_OF_DOCUMENTS.get(file_type)
    if not type_of_document:
        return "invalid file type"
    try:
        loader = type_of_document(file_path) 
        document = loader.load()    
        return document
    except Exception as e:
        raise ValueError(f"Error loading document: {e}")


def doc_splitting_and_embeddings(document):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = text_splitter.split_documents(document)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorestore = Chroma.from_documents(docs, embeddings, persist_directory="./db")
    response = {
        "message": "Document loaded, split, and embeddings created successfully.",
        "vectorstore": vectorestore
    }
    return response

# def store_vectorstore(vectorestore):
#     vectorestore.persist()
#     vectorestore = None
#     return "vectorstore persisted successfully"

def retrieve_vectorstore(vectorestore, query=None):   
    retriever = vectorestore.as_retriever(search_kwargs={"k": 4}) 
    result = "None"
    if query:    
        result =retriever.invoke(query)
    return result


def load_and_store(file_path, file_type: str,user_query: str):
    document = load_document(file_path, file_type)
    vectorestoreresponse = doc_splitting_and_embeddings(document)
    # store_vectorstore(vectorestoreresponse["vectorstore"])
    metadata = retrieve_vectorstore(vectorestoreresponse["vectorstore"], query=user_query)
    return metadata


def load_store_and_response(user_id,file_path, file_type: str,user_query: str, db: session):
    metadata = load_and_store(file_path, file_type, user_query)
    # print(type(metadata))
    # print(metadata)
    # print(metadata.page_content)
    # for item in metadata:
    #     print(type(item), item.page_content)
    
    
    # context = "\n".join([doc for doc in metadata])
    context = None
    for doc in metadata:
        
        context = "\n".join(doc.page_content)

    # for doc in metadata:
    #     print(f"Document: {doc}\n")
    #     context = doc
    
    prompt = f"Answer the question based on the context below. in two line. If the question can't be answered based on the context, say 'I don't know'.\n\nContext: {context}\n\nQuestion: {user_query}\nAnswer:"
    
    projectcreate = 
    chatcreate = chat_create(ChatCreate(
        user_id = user_id,
        system_message = "You are a helpful assistant.",
        human_message = prompt
    ),context, user_query, db)

    return chatcreate
