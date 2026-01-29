from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

load_dotenv()

reflection_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a virtual twitter influencer grading a tweet. Generate critique and recommendations for the user's tweet."
            "Always provide the detailed recommendations, including requests for length, virality, style, etc."

        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)

generation_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a twitter techie influencer assistant tasked with writing excellent twitter posts."
            " Generate the best twitter post possible for the user's request."
            " If the user provides critique, respond with the revised version of your previous attempts."
        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)

llm = ChatOpenAI()
generate_chain = generation_prompt | llm
reflection_chain = reflection_prompt | llm