"""Financial advisor agent implementation"""
import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq

load_dotenv()

def create_finance_advisor():
    """Create and return the finance advisor agent"""
    return Agent(
        name="Finance Advisor",
        role="Expert financial analysis and investment advice",
        model=Groq(id="llama-3.3-70b-versatile"),
        instructions="Provide detailed, data-driven financial analysis and investment insights. Be specific about market trends, stock performance, and investment strategies.",
        markdown=True
    )

def run_financial_advisor():
    """Run the financial advisor with default queries"""
    finance_advisor = create_finance_advisor()
    
    print("="*70)
    print("GROQ Finance Advisor - Tech Market Analysis")
    print("="*70)
    finance_advisor.print_response("Analyze the current tech stock market. Which companies like Apple, Microsoft, and Tesla are performing well? What are the key indicators?")
    
    print("\n" + "="*70)
    print("Investment Strategy Analysis")
    print("="*70)
    finance_advisor.print_response("What is the best investment strategy for someone wanting to build a diversified portfolio with $50,000? Consider stocks, ETFs, and bonds.")
    
    print("\n" + "="*70)
    print("Cryptocurrency Risk Assessment")
    print("="*70)
    finance_advisor.print_response("Explain the risks and opportunities in cryptocurrency investments. What should investors know about Bitcoin and Ethereum in 2026?")

if __name__ == "__main__":
    run_financial_advisor()
