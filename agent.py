import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from vectorstore import get_vectorstore

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

PROMPT_TEMPLATE = """
You are a business intelligence analyst. Use only the competitor information
below to answer the question. Be specific, factual, and concise.

If the information is not available, say: "I don't have enough data yet.
Try adding more URLs and scraping again."

Competitor Data:
{context}

Question: {question}

Answer:"""

prompt = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["context", "question"]
)


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def get_insights(query: str) -> str:
    try:
        vs = get_vectorstore()
        retriever = vs.as_retriever(search_kwargs={"k": 6})

        chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )

        return chain.invoke(query)
    except Exception as e:
        return f"Error getting insights: {str(e)}"