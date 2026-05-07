from pydantic import BaseModel, field_validator, Field
import re

class Feedback(BaseModel):
    name: str = Field(..., min_length = 2, max_length = 50)
    message: str = Field(..., min_length = 10, max_length = 500)

    @field_validator('message')
    @classmethod
    def check_message(cls, value: str):
        banned_words = ["кринж", "рофл", "вайб"]
        for word in banned_words:
            pattern = rf'(?<![а-яё]){word}[а-яё]*(?![а-яё])'
            if re.search(pattern, value, re.IGNORECASE):
                raise ValueError(f"Использование недопустимого слова: {word}")
        
        return value

