from dotenv import load_dotenv

from tools import scrape_news_articles, get_market_benchmark, check_compliance_risks

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage

from pydantic import BaseModel, Field
load_dotenv()


class output_structure(BaseModel):
    summary:str = Field(description="Sumamry of news and benchmarks")
    sentiments:str = Field(description="Market sentiments")
    compliance_status:str = Field(description="Complience risk status")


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
# llm_with_tools = llm.bind_tools


llm_with_struct = llm.with_structured_output(output_structure)
agent = create_agent(llm, tools)



res = agent.invoke(
    {
        "messages": HumanMessage(content="fetch news and run the benchmarks"),
    }
)

print(res)
