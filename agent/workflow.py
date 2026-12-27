from langgraph.checkpoint.postgres import PostgresSaver
from database.db import connect_db, create_table

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from agent.tool import add_reminder,save_note,show_saved


create_table()
pool = connect_db()
checkpointer = PostgresSaver(pool)
checkpointer.setup()


#groq llm 
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

agent = create_agent(
    model = llm,
    tools=[add_reminder,save_note,show_saved],
    system_prompt = ("You are a helpful health voice assistant Reply in short, simple sentences. Give general health information, not a diagnosis. For serious symptoms, tell the user to get medical help immediately."),
    checkpointer=checkpointer
)


def ask_agent(text,thread_id):
    config = {'configurable':{'thread_id':thread_id}}
    result = agent.invoke({"messages": [{"role": "user", "content": text}]}, config)
    return result["messages"][-1].content

