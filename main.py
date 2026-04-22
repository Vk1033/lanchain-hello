from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()


def main():

    name="Elon Musk"
    summary_template= "give me a short summary about {name} and 3 fun facts."
    prompt=PromptTemplate(input_variables=["name"],template=summary_template)
    model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")
    chain=prompt|model
    response = chain.invoke({"name":name})
    print(response.text)


if __name__ == "__main__":
    main()
