from dotenv import load_dotenv

from tools import scrape_news_articles, get_market_benchmark, check_compliance_risks

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage

load_dotenv()

tools = [scrape_news_articles, get_market_benchmark, check_compliance_risks]

prompt = PromptTemplate.from_template("Answer the questions using the provided tools")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_tokens=None,
    reasoning_format="parsed",
    timeout=None,
    max_retries=2,
    tools=tools,
)

agent = create_agent(llm, tools)

res = agent.invoke(
    {
        "messages": HumanMessage(content="fetch news and run the benchmarks"),
    }
)

print(res)
