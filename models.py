from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class DifficultyLevel(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

class QuestionType(str, Enum):
    MCQ = "mcq"
    SHORT_ANSWER = "short_answer"

class TopicRequest(BaseModel):
    topic: str

class TopicExplanation(BaseModel):
    topic: str
    explanation: str
    example: str
    use_case: str

class QuestionOption(BaseModel):
    id: str
    text: str

class Question(BaseModel):
    id: str
    text: str
    type: QuestionType
    difficulty: DifficultyLevel
    options: Optional[List[QuestionOption]] = None

class QuizGenerationRequest(BaseModel):
    topic: str
    difficulty: DifficultyLevel
    amount: int = 5
    user_id: Optional[str] = None

class AnswerSubmission(BaseModel):
    question_id: str
    answer: str

class QuestionFeedback(BaseModel):
    question_id: str
    is_correct: bool
    correct_answer: str
    feedback: str

class QuizResult(BaseModel):
    session_id: str
    topic: str
    total_questions: int
    correct_answers: int
    wrong_answers: int
    score: float
    accuracy: float
    feedback: List[QuestionFeedback]
    improvement_areas: str
