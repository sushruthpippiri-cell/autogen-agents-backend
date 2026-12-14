# AutoGen Agents – FastAPI backend

Ten AutoGen `AssistantAgent`s exposed as POST routes `/autogen/agent1` … `/autogen/agent10`.

| Route | Agent |
|---|---|
| /autogen/agent1 | Research Assistant |
| /autogen/agent2 | Blog Writer |
| /autogen/agent3 | Code Reviewer |
| /autogen/agent4 | Travel Planner |
| /autogen/agent5 | Fitness Coach |
| /autogen/agent6 | Recipe Chef |
| /autogen/agent7 | Email Drafter |
| /autogen/agent8 | Study Tutor |
| /autogen/agent9 | Product Marketer |
| /autogen/agent10 | Summarizer |

## Run
```
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
uvicorn app:app --reload
```

## Use
```
curl -X POST localhost:8000/autogen/agent1 -H 'Content-Type: application/json' -d '{"input": "hello"}'
# -> {"output": "..."}
```
