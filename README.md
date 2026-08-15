# Financial Advisor AI

An intelligent financial advisor powered by Groq's LLaMA 3.3 70B model and PhiData agents. Get real-time financial analysis, investment strategies, and market insights.

## Features

- **Tech Market Analysis**: Analyze performance of major tech stocks (Apple, Microsoft, Tesla)
- **Portfolio Strategy**: Diversified investment recommendations for $50K+ portfolios
- **Cryptocurrency Insights**: Bitcoin & Ethereum risk/opportunity assessment
- **Real-time Data**: Integration with YFinance for live stock data
- **AI-Powered**: Using Groq's latest LLaMA 3.3 70B model for fast, accurate analysis

## Quick Start

### Prerequisites

- Python 3.12+
- Conda (Miniconda or Anaconda)
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/panchaldhruv0893/financial-advisor
cd financial-advisor
```

2. **Create conda environment**
```bash
conda create -p venv python==3.12
conda activate venv
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
# Copy template
cp .env.example .env

# Add your API keys to .env
# GROQ_API_KEY=your_groq_key
# OPENAI_API_KEY=your_openai_key
# PHI_API_KEY=your_phi_key
```

5. **Run the financial advisor**
```bash
python financial_agent.py
```

## API Keys

### Get Your API Keys

1. **Groq API Key** (Free)
   - Visit: https://console.groq.com
   - Create new API key
   - Add to `.env`: `GROQ_API_KEY=your_key`

2. **OpenAI API Key** (Optional)
   - Visit: https://platform.openai.com/api-keys
   - Create new API key
   - Add to `.env`: `OPENAI_API_KEY=your_key`

3. **PhiData API Key** (Optional)
   - Visit: https://www.phidata.com
   - Create API key if using PhiData services
   - Add to `.env`: `PHI_API_KEY=your_key`

## Project Structure

```
financial-advisor/
├── financial_agent.py      # Main agent script
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not tracked)
├── .gitignore             # Git ignore rules
├── README.md              # This file
└── venv/                  # Python environment
```

## Usage

### Run Financial Analysis

```bash
conda activate venv
python financial_agent.py
```

This will:
1. Analyze current tech stock market
2. Create diversified portfolio strategy for $50K
3. Assess cryptocurrency risks and opportunities

### Example Output

```
==================================================
GROQ Finance Advisor - Tech Market Analysis
==================================================

Current Tech Stock Market Analysis

The current tech stock market is experiencing a mix of growth and volatility...

Top Performing Tech Companies:
1. Apple (AAPL): 10% YTD return
2. Microsoft (MSFT): 20%+ YTD return
3. Tesla (TSLA): 5% YTD return
```

## Architecture

### Agents

- **Finance Advisor**: Groq-powered analysis agent
  - Model: llama-3.3-70b-versatile
  - Speed: ~2-3 seconds per query
  - Cost: Free tier available

- **OpenAI Analyst**: (Optional) GPT-4o powered agent
  - Requires paid OpenAI subscription

### Technology Stack

- **Framework**: PhiData
- **LLM**: Groq (llama-3.3-70b)
- **Market Data**: YFinance
- **Environment**: Python 3.12 + Conda
- **API Gateway**: FastAPI (optional)

## Configuration

### Model Selection

Edit `financial_agent.py` to change models:

```python
# Use different Groq model
model=Groq(id="mixtral-8x7b-32768")

# Use different OpenAI model
model=OpenAIChat(id="gpt-4")
```

### Custom Queries

Modify the main block to ask custom questions:

```python
finance_advisor.print_response("Your question here?")
```

## Performance

- **Response Time**: 2-4 seconds per query
- **Model**: llama-3.3-70b-versatile (free tier)
- **Accuracy**: State-of-the-art LLM reasoning

## Roadmap

- [ ] FastAPI web interface
- [ ] Real-time stock price updates
- [ ] Portfolio tracking dashboard
- [ ] Email alerts for market changes
- [ ] Multi-portfolio support
- [ ] Advanced technical analysis

## Troubleshooting

### "API Key Error"
- Verify `.env` file has correct keys
- Check Groq API key at: https://console.groq.com

### "Module Not Found"
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### "Rate Limit Exceeded"
- Wait a few seconds between requests
- Groq free tier has usage limits

## Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open Pull Request

## License

This project is open source and available under the MIT License.

## Support

- Issues: https://github.com/panchaldhruv0893/financial-advisor/issues
- Discussions: https://github.com/panchaldhruv0893/financial-advisor/discussions

## Disclaimer

**This tool is for educational and informational purposes only.** It is not financial advice. Always consult with a qualified financial advisor before making investment decisions.

## Author

- **Dhruv Panchal** - [@panchaldhruv0893](https://github.com/panchaldhruv0893)

## Acknowledgments

- [PhiData](https://www.phidata.com) - Agent framework
- [Groq](https://groq.com) - LLM inference
- [YFinance](https://finance.yahoo.com) - Market data

---

**Built with ❤️ using Groq, PhiData, and Claude Code**
