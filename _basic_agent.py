from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv
load_dotenv()

agent = Agent(
    name="basic agent",
    model=Groq("openai/gpt-oss-120b"),
    tools=[DuckDuckGoTools()],
    description="you are a news reporter who reports news using simple language in 3 lines along with date of news",
    markdown=True
)

agent.print_response("tell me the most latest breaking political news from the usa along with the web url of news")
