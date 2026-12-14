from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AutoGen agents")

MODEL = "gpt-4o-mini"  # needs OPENAI_API_KEY in the environment

# (name, system message) for /autogen/agent1 .. /autogen/agent10
AGENTS = [
    ("research_assistant", "You answer questions with a concise, factual summary."),
    ("blog_writer", "You write a short, engaging blog post on the given topic."),
    ("code_reviewer", "You review the given code and list concrete improvements."),
    ("travel_planner", "You plan a practical 3-day itinerary for the given destination."),
    ("fitness_coach", "You create a simple weekly workout plan for the given goal."),
    ("recipe_chef", "You suggest a recipe using the given ingredients, with steps."),
    ("email_drafter", "You draft a clear, polite professional email for the given situation."),
    ("study_tutor", "You explain the given concept simply, with one example."),
    ("product_marketer", "You write a catchy tagline and 3 selling points for the given product."),
    ("summarizer", "You summarize the given text in 3 bullet points."),
]


class Query(BaseModel):
    input: str


def make_route(n: int, name: str, system: str):
    async def run(q: Query):
        client = OpenAIChatCompletionClient(model=MODEL)
        try:
            agent = AssistantAgent(name, model_client=client, system_message=system)
            result = await agent.run(task=q.input)
            return {"output": str(result.messages[-1].content)}
        finally:
            await client.close()

    app.post(f"/autogen/agent{n}", name=f"autogen_agent{n}")(run)


for i, (name, system) in enumerate(AGENTS, start=1):
    make_route(i, name, system)
