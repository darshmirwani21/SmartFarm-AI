from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn
from rag_system import FarmRAGSystem
from knowledge_base import AgriculturalKnowledgeBase
from weather_service import WeatherService
from config import Config

# Initialize FastAPI app
app = FastAPI(
    title="FarmLLM - Agricultural RAG System",
    description="A RAG-powered LLM system optimized for farmers with agricultural knowledge and weather integration",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
config = Config()
rag_system = FarmRAGSystem()
knowledge_base = AgriculturalKnowledgeBase()
weather_service = WeatherService()

# Load agricultural knowledge into RAG system
print("Loading agricultural knowledge base...")
documents = knowledge_base.get_documents()
rag_system.add_documents(documents)
print(f"Loaded {len(documents)} agricultural knowledge documents")

# Pydantic models
class QueryRequest(BaseModel):
    question: str
    include_sources: bool = True

class QueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]] = []
    timestamp: str

class WeatherRequest(BaseModel):
    latitude: float
    longitude: float
    days: int = 5

class WeatherResponse(BaseModel):
    current_weather: Dict[str, Any]
    forecast: Dict[str, Any]
    agricultural_advice: List[str]

class KnowledgeRequest(BaseModel):
    category: Optional[str] = None
    crop: Optional[str] = None

# API Routes
@app.get("/")
async def root():
    return {
        "message": "FarmLLM - Agricultural RAG System",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "services": ["rag", "weather", "knowledge_base"]}

@app.post("/query", response_model=QueryResponse)
async def query_rag(request: QueryRequest):
    """Query the RAG system with agricultural questions"""
    try:
        result = rag_system.query(request.question)
        
        response = QueryResponse(
            answer=result["answer"],
            sources=result["source_documents"] if request.include_sources else [],
            timestamp=result.get("timestamp", "")
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@app.post("/weather", response_model=WeatherResponse)
async def get_weather_advice(request: WeatherRequest):
    """Get weather information and agricultural advice"""
    try:
        weather_data = weather_service.get_agricultural_weather_advice(
            request.latitude, 
            request.longitude
        )
        
        return WeatherResponse(
            current_weather=weather_data["current_conditions"],
            forecast=weather_data["forecast"],
            agricultural_advice=weather_data["agricultural_advice"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting weather data: {str(e)}")

@app.get("/knowledge/categories")
async def get_knowledge_categories():
    """Get available knowledge categories"""
    categories = list(set(item["category"] for item in knowledge_base.knowledge_data))
    return {"categories": categories}

@app.post("/knowledge/search")
async def search_knowledge(request: KnowledgeRequest):
    """Search knowledge base by category or crop"""
    try:
        if request.category:
            results = knowledge_base.get_knowledge_by_category(request.category)
        elif request.crop:
            results = knowledge_base.get_crop_specific_knowledge(request.crop)
        else:
            results = knowledge_base.knowledge_data
        
        return {"results": results, "count": len(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching knowledge: {str(e)}")

@app.get("/similar/{query}")
async def get_similar_documents(query: str, k: int = 5):
    """Get documents similar to the query"""
    try:
        similar_docs = rag_system.get_similar_documents(query, k)
        return {"documents": similar_docs, "count": len(similar_docs)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error finding similar documents: {str(e)}")

@app.get("/stats")
async def get_system_stats():
    """Get system statistics"""
    try:
        # Get vectorstore stats
        collection = rag_system.vectorstore._collection
        doc_count = collection.count()
        
        return {
            "vectorstore_documents": doc_count,
            "knowledge_base_items": len(knowledge_base.knowledge_data),
            "categories": len(set(item["category"] for item in knowledge_base.knowledge_data)),
            "crops_covered": len(set(
                item["metadata"]["crop"] 
                for item in knowledge_base.knowledge_data 
                if "crop" in item["metadata"]
            ))
        }
    except Exception as e:
        return {"error": f"Could not retrieve stats: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=config.HOST,
        port=config.PORT,
        reload=config.DEBUG
    )
