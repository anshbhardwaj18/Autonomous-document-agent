from app.services.llm_services import generate_response
from app.prompts.planner_prompts import PLANNER_PROMPT
from app.utils.parser import parse_json

def create_plan(user_request: str):

    prompt = PLANNER_PROMPT.format(
        request=user_request
    )

    response = generate_response(prompt)

    return parse_json(response)