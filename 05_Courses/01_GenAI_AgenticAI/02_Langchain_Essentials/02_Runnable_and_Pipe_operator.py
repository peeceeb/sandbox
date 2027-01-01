from pathlib import Path
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

model = init_chat_model("groq:openai/gpt-oss-120b", temperature=0)
print(type(model).__module__, type(model).__name__)

prompt = ChatPromptTemplate.from_messages([("system", "Answer in {language}."), ("human", "{question}")])
chain = prompt | model | StrOutputParser()
print(chain.invoke({"language": "French", "question": "Say good morning."}))