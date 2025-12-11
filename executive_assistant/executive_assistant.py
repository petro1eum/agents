from agency_swarm import Agent, ModelSettings
from openai.types.shared import Reasoning


executive_assistant = Agent(
    name="executive_assistant",
    description="An executive assistant that manages schedules, communications, and administrative tasks",
    instructions="./instructions.md",
    files_folder="./files",
    tools_folder="./tools",
    model="gpt-5.1",
    model_settings=ModelSettings(
        reasoning=Reasoning(effort="medium", summary="auto"),
    ),
)
