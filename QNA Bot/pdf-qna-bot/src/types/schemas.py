from pydantic import BaseModel
from typing import List, Optional

class PDFChunk(BaseModel):
    text: str
    metadata: Optional[dict] = None

class QuestionAnswer(BaseModel):
    question: str
    answer: str
    source_chunks: List[PDFChunk] = []