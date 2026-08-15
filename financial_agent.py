import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq

load_dotenv()

# Groq-powered financial advisor
finance_advisor = Agent(
    name="Finance Advisor",
    role="Expert financial analysis and investment advice",
    model=Groq(id="llama-3.3-70b-versatile"),
    instructions="Provide detailed, data-driven financial analysis and investment insights. Be specific about market trends, stock performance, and investment strategies.",
    markdown=True
)

if __name__ == "__main__":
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
