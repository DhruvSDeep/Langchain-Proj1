import ollama
from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3.2", temperature=0)

prompt = ChatPromptTemplate.from_messages([(
    "system", "You are a helpful assistant that specializes in {topic}."),
    ("user", "{question}")
])
output_parser = StrOutputParser()

chain = prompt | llm | output_parser

a = chain.invoke({
    "topic": "furniture",
    "question": "Write a short haiku about sofas."
})

print(a)


@tool
def movieTool(title: str) -> str:
    """
    Use this tool to get information on a movie, like its director, plot, revenue, critic ratings, and more. 
    """

    apiKey = "b8297f04"
    url = f"http://www.omdbapi.com/?t={title}&apikey={apiKey}"

    