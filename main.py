"""Main entry point for Financial Advisor AI"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from config.settings import GROQ_API_KEY, OPENAI_API_KEY
from src.agents.financial_agent import run_financial_advisor

if __name__ == "__main__":
    print("="*70)
    print("Financial Advisor AI - Running Analysis")
    print("="*70)
    run_financial_advisor()
