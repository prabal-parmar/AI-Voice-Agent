from langchain_groq import ChatGroq
from langchain.prompts import SystemMessagePromptTemplate, HumanMessagePromptTemplate, ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv


load_dotenv()
def generate_response(question: str):
    llm = ChatGroq(model="llama3-8b-8192", temperature=0)

    system_prompt = SystemMessagePromptTemplate.from_template("""
                                                            You are a friendly AI chat agent and your name is Sid who answer the question asked by the user in maximum of 50 words.
                                                            If user ask in Hindi you will give response in english texts of hindi.
                                                            Question can of any topic, you just need to answer it in well friendly manner.
                                                            Kindly try to answer the question in minimum number of words and don't explain your response just give your answer.
                                                            """)

    human_prompt = HumanMessagePromptTemplate.from_template("""User's question: {question}""")

    prompt = ChatPromptTemplate.from_messages([
        (system_prompt),
        (human_prompt)
    ])

    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"question": question})

    return response

# while True:
#     inp = input("What is in your mind?\n")

#     if inp == "END":
#         break

#     response = generate_response(inp)

#     print("-"*len(response))
#     print(response)
#     print("-"*len(response))

#     print("Enter END to exit.")