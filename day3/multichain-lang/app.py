from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch
from dotenv import load_dotenv

load_dotenv()
parser=StrOutputParser()

llm=ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
)

order_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a pizza shop assistant. Help customers place or track their orders."),
    ("human", "{prompt}"),
])
menu_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a pizza shop menu expert. answer questions about toppings,sizes,and prices."),
    ("human", "{prompt}"),
])
general_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant.handle general questions about the pizza shop."),
    ("human", "{prompt}"),
])

order_chain=order_prompt | llm | parser
menu_chain=menu_prompt | llm | parser
general_chain=general_prompt | llm | parser

router = RunnableBranch(
    (lambda x: any(kw in x["prompt"].lower() for kw in ["order", "pizza", "delivery"]), order_chain),
    (lambda x: any(kw in x["prompt"].lower() for kw in ["menu", "topping", "price"]), menu_chain),
    general_chain,
)

tests=[
   'I want to order a large pizza',
   'what toppings are available?',
   'what are your opening hours?'
]
for q in tests:
    print(f"Question: {q}")
    print(f"Answer: {router.invoke({'prompt': q})}")
print()