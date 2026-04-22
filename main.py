from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def main():
    model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")
    response = model.invoke("Hello, how are you?")
    print(response.text)


if __name__ == "__main__":
    main()
