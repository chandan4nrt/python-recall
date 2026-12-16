from typing import Literal
from pydantic import BaseModel, Field, ValidationError

# 1. Define your IntentRoute model here
class IntentRoute(BaseModel):
    intent: Literal["search_docs", "create_ticket", "general_chat"]
    confidence: float = Field(ge=0.0, le=1.0)
    search_query: str | None = None

# 2. Implement parse_llm_route(raw_json: str) here
def parse_llm_route(raw_json: str) -> IntentRoute | None:
    try:
        return IntentRoute.model_validate_json(raw_json)
    except ValidationError as e:
         print(f"LLM output validation failed: {e.error_count()} error(s)")
         return None
    

# 3. Test cases
valid_output = '{"intent": "search_docs", "confidence": 0.92, "search_query": "reset API key"}'
bad_output = '{"intent": "delete_database", "confidence": 1.5}'

print("Test 1:", parse_llm_route(valid_output))
print("Test 2:", parse_llm_route(bad_output))
