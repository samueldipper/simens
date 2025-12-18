"""Pydantic models for API requests and responses."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class QueryRequest(BaseModel):
    """Request model for querying the AI news assistant."""
    
    question: str = Field(..., description="The question to ask about AI news")
    top_k: Optional[int] = Field(5, description="Number of results to return")
    

class NewsSource(BaseModel):
    """Model representing a news source."""
    
    title: str
    content: str
    category: Optional[str] = None
    date: Optional[str] = None
    url: Optional[str] = None
    similarity_score: float


class QueryResponse(BaseModel):
    """Response model for query results."""
    
    answer: str = Field(..., description="The generated answer")
    sources: List[NewsSource] = Field(..., description="Source documents used")
    related_news: List[NewsSource] = Field(default_factory=list, description="Related news articles")
    

class HealthResponse(BaseModel):
    """Health check response."""
    
    status: str
    version: str
    documents_indexed: int


class IngestResponse(BaseModel):
    """Response for data ingestion."""
    
    status: str
    documents_processed: int
    message: str

