"""Configuration settings"""
import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PHI_API_KEY = os.getenv("PHI_API_KEY")

# Model Configuration
GROQ_MODEL = "llama-3.3-70b-versatile"
OPENAI_MODEL = "gpt-4o"

# Application Settings
LOG_LEVEL = "INFO"
DEBUG = False
