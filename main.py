from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from langchain.agents import create_agent
from langchain.agents.structured_output import ProviderStrategy
from langchain_core.messages import HumanMessage

from langchain_tavily import TavilySearch


load_dotenv()


# Old Pydantic response schema version:
#
# from typing import List
# from pydantic import BaseModel, Field
#
#
# class Source(BaseModel):
#     """Schema for a source used by the agent"""
#
#     url: str = Field(description="The URL of the source")
#
#
# class AgentResponse(BaseModel):
#     """Schema for agent response with answer and sources"""
#
#     answer: str = Field(description="The agent's answer to the query")
#     sources: List[Source] = Field(
#         default_factory=list,
#         description="List of sources used to generate the answer",
#     )
#
#
# agent = create_agent(
#     model=llm,
#     tools=tools,
#     response_format=ProviderStrategy(AgentResponse),
# )


job_details_schema = {
    "title": "JobSearchResults",
    "type": "object",
    "description": "Job postings found for the query",
    "properties": {
        "jobs": {
            "type": "array",
            "description": "List of job postings",
            "items": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Title of the job"},
                    "description": {
                        "type": "string",
                        "description": "Description of the job",
                    },
                    "link": {"type": "string", "description": "Link to the job"},
                },
                "required": ["title", "description", "link"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["jobs"],
    "additionalProperties": False,
}


# job_details_schema = {
#     "type": "object",
#     "description": "Job Information of the query",
#     "properties": {
#         "title": {"type": "string", "description": "Title of the job"},
#         "Job description": {"type": "string", "description": "description of the job"},
#         "Link": {"type": "string", "description": "Link of the job"},
#     },
#     "required": ["title", "Job description", "Link"]
# }


llm = ChatOpenAI(model="gpt-4o")
tools = [TavilySearch()]
agent = create_agent(
    model=llm,
    tools=tools,
    response_format=ProviderStrategy(job_details_schema),
)


def main():
    print("Hello from langchain-learn!")

    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details?"
            )
        }
    )
    print(result["structured_response"])


if __name__ == "__main__":
    main()
