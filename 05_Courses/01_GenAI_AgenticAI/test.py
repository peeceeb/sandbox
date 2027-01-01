from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
for name in ["groq:openai/gpt-oss-120b", "groq:openai/gpt-oss-20b", "google_genai:gemini-3.5-flash-lite"]:
    model = init_chat_model(name)
    print(name, "->", model.invoke("Reply with the single word: ready").text)

embedder = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
print(len(embedder.embed_query("hello")), "numbers in one embedding")