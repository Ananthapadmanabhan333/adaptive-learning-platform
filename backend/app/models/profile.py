from pydantic import BaseModel

class CognitiveProfile(BaseModel):
    user_id: str
    attention_span_ms: int = 1500000  # Default 25 mins
    frustration_level: float = 0.0    # 0.0 to 1.0
    dominant_style: str = "visual"

class ChatRequest(BaseModel):
    user_id: str
    message: str
    current_node_id: str

class ChatResponse(BaseModel):
    response: str
    status: str
