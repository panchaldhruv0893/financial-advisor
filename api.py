"""FastAPI application for Vercel deployment"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq

load_dotenv()

app = FastAPI(
    title="Financial Advisor AI",
    description="AI-powered financial advisor using Groq LLMs",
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

# Initialize the agent
finance_advisor = Agent(
    name="Finance Advisor",
    role="Expert financial analysis and investment advice",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions="Provide detailed, data-driven financial analysis and investment insights.",
    markdown=True
)

class QueryRequest(BaseModel):
    query: str

class HealthResponse(BaseModel):
    status: str
    message: str

@app.get("/", response_class=FileResponse)
async def serve_ui():
    """Serve the UI"""
    return "index.html"

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "message": "Financial Advisor AI is running"
    }

@app.post("/api/analyze")
async def analyze(request: QueryRequest):
    """Analyze financial query"""
    try:
        response = finance_advisor.run(message=request.query, stream=False)
        return {
            "status": "success",
            "query": request.query,
            "response": response.messages[-1].content if response.messages else "No response"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/tech-analysis")
async def tech_analysis():
    """Analyze tech market"""
    try:
        response = finance_advisor.run(
            message="Analyze the current tech stock market. Which companies like Apple, Microsoft, and Tesla are performing well?",
            stream=False
        )
        return {
            "status": "success",
            "analysis": response.messages[-1].content if response.messages else "No response"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/api/portfolio-strategy")
async def portfolio_strategy():
    """Get portfolio diversification strategy"""
    try:
        response = finance_advisor.run(
            message="What is the best investment strategy for someone wanting to build a diversified portfolio with $50,000?",
            stream=False
        )
        return {
            "status": "success",
            "strategy": response.messages[-1].content if response.messages else "No response"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/api/crypto-analysis")
async def crypto_analysis():
    """Analyze cryptocurrency risks"""
    try:
        response = finance_advisor.run(
            message="Explain the risks and opportunities in cryptocurrency investments. What about Bitcoin and Ethereum?",
            stream=False
        )
        return {
            "status": "success",
            "analysis": response.messages[-1].content if response.messages else "No response"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3000)
