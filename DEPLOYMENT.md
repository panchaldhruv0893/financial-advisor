# Vercel Deployment Guide

Deploy your Financial Advisor AI to Vercel with one click!

## Quick Deploy

### Option 1: Deploy Button (Easiest)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fpanchaldhruv0893%2Ffinancial-advisor&env=GROQ_API_KEY,OPENAI_API_KEY,PHI_API_KEY)

### Option 2: Manual Deployment

#### Step 1: Install Vercel CLI
```bash
npm i -g vercel
```

#### Step 2: Authenticate
```bash
vercel login
```

#### Step 3: Deploy
```bash
cd ~/Documents/financial-advisor
vercel --prod
```

#### Step 4: Set Environment Variables
In Vercel Dashboard:
1. Go to Project Settings → Environment Variables
2. Add:
   - `GROQ_API_KEY` = your_groq_key
   - `OPENAI_API_KEY` = your_openai_key
   - `PHI_API_KEY` = your_phi_key

## API Endpoints

Once deployed, your API will be available at `https://your-deployment.vercel.app`

### Health Check
```bash
GET https://your-deployment.vercel.app/
```

### Analyze Custom Query
```bash
POST https://your-deployment.vercel.app/api/analyze
Content-Type: application/json

{
  "query": "What are the best tech stocks to invest in?"
}
```

### Tech Market Analysis
```bash
POST https://your-deployment.vercel.app/api/tech-analysis
```

### Portfolio Strategy
```bash
POST https://your-deployment.vercel.app/api/portfolio-strategy
```

### Cryptocurrency Analysis
```bash
POST https://your-deployment.vercel.app/api/crypto-analysis
```

## Example Usage

```bash
# Health check
curl https://your-deployment.vercel.app/

# Analyze custom query
curl -X POST https://your-deployment.vercel.app/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"query":"Analyze Tesla stock performance"}'

# Tech analysis
curl -X POST https://your-deployment.vercel.app/api/tech-analysis

# Portfolio strategy
curl -X POST https://your-deployment.vercel.app/api/portfolio-strategy

# Crypto analysis
curl -X POST https://your-deployment.vercel.app/api/crypto-analysis
```

## Next Steps

1. **Monitor Logs**
   ```bash
   vercel logs
   ```

2. **View Dashboard**
   ```bash
   vercel dashboard
   ```

3. **Custom Domain**
   - Add domain in Vercel Dashboard
   - Update DNS settings

4. **CI/CD**
   - Auto-deploys on `git push` to main branch

## Troubleshooting

### "Module not found" error
- Ensure `requirements.txt` has all dependencies
- Run locally: `pip install -r requirements.txt`

### API Key errors
- Verify environment variables in Vercel Dashboard
- Check API keys are valid

### Timeout errors
- Groq responses might be slow on free tier
- Consider upgrading API limits

## Cost

- **Vercel**: Free tier includes 100GB bandwidth/month
- **Groq**: Free tier available
- **Total**: Potentially free deployment!

## Support

- Vercel Docs: https://vercel.com/docs
- Groq Docs: https://console.groq.com/docs
- Repository: https://github.com/panchaldhruv0893/financial-advisor

