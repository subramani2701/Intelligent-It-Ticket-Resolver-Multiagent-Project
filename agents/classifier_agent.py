import os
from pathlib import Path
from autogen import AssistantAgent

from utility.prompt import classifier_prompt
from utility.llm_config import llm_config

from dotenv import load_dotenv
load_dotenv()

config_list = [{
    "model": "llama-3.3-70b-versatile",
    "api_key": os.environ.get("GROQ_API_KEY"),
    "api_type": "groq"
}]


def get_classifier_agent():

    agent_cls = AssistantAgent(
        name="ClassifierAgent",
        llm_config=llm_config,
        system_message = classifier_prompt
    )
    return agent_cls