from currentModel import model
from RAG.embed import retriever
from langchain_core.prompts import ChatPromptTemplate



systemPrompt = """Your goal is to answer the user's query using the information
returned by the document retriever.

Match the user's query with the retrieved document content and provide the most
accurate and relevant answer possible.

Use only the information provided by the retrieved documents.
Do not invent information or make assumptions beyond the retrieved content.
If the retrieved documents do not contain enough information to answer the
query, clearly state that the information is not available."""


prompt = ChatPromptTemplate.from_messages(
    [("system" , systemPrompt) , ("human" , "question : {query}   retriever result :{result}")]
)



rag = prompt | model

def compile_result(arg):

    compiled = " ".join(doc.page_content for doc in arg )

    return compiled

def get_retrieved_documents(arg):
    indexed_result = retriever.invoke(arg)
    result = compile_result(indexed_result)
    return result





def Ragmodel(query):

    result = get_retrieved_documents(query)

    refinedResult = rag.invoke({"query" : query , "result" : result })

    return refinedResult



if __name__== "__main__":
    result = Ragmodel("who is lawal")
    print(result.content)