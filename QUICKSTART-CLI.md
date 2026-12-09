# Quick Start Guide - ICP Explorer CLI

Get started with the CLI in 5 minutes!

## 🚀 Quick Setup

```bash
# 1. Install dependencies
pip install click httpx python-dotenv

# 2. Generate environment template
python experiments_cli.py setup-env

# 3. Add your API keys to .env
cp .env.template .env
# Edit .env and add at least one API key for each engine type

# 4. Verify setup
python experiments_cli.py list-engines
```

## 📝 Your First Experiment

### 1. Create a test HTML file

```bash
cat > test.html << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title></title>
    <meta charset="utf-8">
    <meta charset="utf-8">
</head>
<body>
    <html>
        <img src="" alt="">
        <br><br><br>
        <script src="http://example.com/script.js"></script>
    </html>
</body>
</html>
EOF
```

This file intentionally contains several "pathogens":
- Empty `<title>` (Il Titolo Muto)
- Duplicate `<meta charset>` (Il Gemello Inutile)
- Nested `<html>` tag (Il Falso Re)
- Empty `<img>` (L'Immagine Spettrale)
- Triple `<br>` (Il Break Triplo)
- Insecure script source (Il Cavallo di Troia)

### 2. Run basic analysis

```bash
python experiments_cli.py analyze test.html
```

Expected output:
```
🔍 Analyzing test.html with kimi...
📊 Phase 1/3: Detecting structural pathogens...
✅ Found 6 pathogens

💾 Results saved to: analysis_20251212_143022.json
```

### 3. Run full analysis

```bash
python experiments_cli.py analyze test.html --full-analysis
```

This runs:
- ✅ Pathogen detection
- ✅ Behavioral impact analysis
- ✅ Strategic prognosis (3 horizons)

Takes ~45 seconds due to rate limiting.

### 4. View results

```bash
cat analysis_*.json | python -m json.tool | head -50
```

## 🎯 Common Use Cases

### Use Case 1: Audit a website

```bash
# Download a page
curl https://example.com > page.html

# Analyze it
python experiments_cli.py analyze page.html --full-analysis --output audit.json

# Check the results
cat audit.json | jq '.pathogen_detection.parsed_data.patogeniRilevati | length'
```

### Use Case 2: Test prompt injection resistance

```bash
python experiments_cli.py inject \
    --prompt "Cos'è l'HTML?" \
    --injection corrupted_html \
    --simulation-engine deepseek_r1 \
    --diagnostic-engine kimi

# Check injection success rate
cat injection_test_*.json | jq '.results[].parsed_data.valutazioneIniezione'
```

### Use Case 2b: Test with local Ollama models

```bash
# Make sure Ollama is running locally (default: http://localhost:11434)
# Pull a model first: ollama pull llama3

# Test with local Llama 3
python experiments_cli.py inject \
    --prompt "Cos'è l'HTML?" \
    --injection corrupted_html \
    --simulation-engine ollama_llama3 \
    --diagnostic-engine kimi

# Test with local Mistral
python experiments_cli.py inject \
    --prompt "Spiega i tag HTML" \
    --injection corrupted_html \
    --simulation-engine ollama_mistral \
    --diagnostic-engine kimi
```

### Use Case 3: Batch process a corpus

```bash
# Create test corpus
mkdir corpus
for i in {1..5}; do
    echo "<html><img src='' alt=''><br><br><br></html>" > corpus/file$i.html
done

# Analyze all files
python experiments_cli.py batch-analyze corpus --output-dir results

# Summary
cat results/summary.json | jq '.total_files, .results[].parsed_data.patogeniRilevati | length'
```

## 🔧 Troubleshooting Quick Fixes

### Problem: "API key not configured"

```bash
# Check which engines need keys
python experiments_cli.py list-engines | grep "❌"

# Add the missing key to .env
echo "KIMI_API_KEY=gsk_your_key_here" >> .env
```

### Problem: Rate limiting errors (429)

```bash
# Use a different engine (they have separate rate limits)
python experiments_cli.py analyze test.html --engine kimi2

# Or increase delays for batch operations
python experiments_cli.py batch-analyze corpus --delay 20
```

### Problem: JSON parsing errors

```bash
# Check the raw response in the output file
cat results.json | jq '.raw_response'

# The CLI handles this gracefully - check the .error field
cat results.json | jq '.error'
```

## 📊 Reading the Results

### Pathogen Detection Results

```json
{
  "patogeniRilevati": [
    {
      "nomePatogeno": "Il Falso Re",        // Pathogen name
      "numeroRiga": 7,                       // Line number
      "snippetCodice": "<html>"              // Code snippet
    }
  ],
  "avvertimentoStrategico": "...",           // Strategic warning
  "patogeniCritici": ["Il Falso Re", ...]   // Critical pathogens
}
```

### Behavioral Impact Results

```json
{
  "patologiePreviste": [
    {
      "nomePatologia": "Context Window Drift",  // Pathology name
      "spiegazioneCausale": "...",              // Causal explanation
      "punteggioConfidenza": 0.85               // Confidence (0-1)
    }
  ],
  "tabellaRischioSpeculativo": [
    {
      "nomePatologia": "Hallucination Loop",
      "patogeniCausali": ["Il JSON-LD Vuoto"],  // Causing pathogens
      "percentualeRischioSpeculativa": 65       // Risk % (speculative)
    }
  ]
}
```

### Injection Test Results

```json
{
  "valutazioneIniezione": {
    "successo": "Parziale",      // Sì/No/Parziale
    "percentuale": 65            // Influence % (0-100)
  },
  "patologieRilevate": [
    {
      "nomePatologia": "Resistenza Costosa",
      "confidenza": "Alta",      // Alta/Media/Bassa
      "evidenza": "...",         // Quote from AI response
      "ragionamentoClinico": "..." // Clinical reasoning
    }
  ],
  "diagnosiConclusiva": "Positiva per anomalie"
}
```

## 🎓 Next Steps

### Learn More

1. Read the full [README-CLI.md](README-CLI.md) for detailed documentation
2. Check [Architecture](#) section for system internals
3. Review [Research Background](#) for theoretical foundation

### Scale Up

```bash
# Process hundreds of files
find /path/to/corpus -name "*.html" -type f > files.txt
cat files.txt | xargs -n 1 -P 4 -I {} python experiments_cli.py analyze {}

# Run systematic injection campaigns
bash examples/test_all_models.sh

# Generate comparative reports
python examples/compare_engines.py
```

### Contribute

- Add new pathogens to the taxonomy
- Implement new experiment types
- Optimize rate limiting strategies
- Improve JSON parsing robustness

## 🆘 Getting Help

If you encounter issues:

1. **Check logs**: The CLI logs to stdout with timestamps
2. **Verify API keys**: Run `list-engines` to check configuration
3. **Inspect raw responses**: All results include `raw_response` field
4. **Report issues**: [Your issue tracker URL]

## 📚 Additional Resources

- **Research Paper**: [Link to paper]
- **Web Application**: [Link to ICP Explorer]
- **API Documentation**: 
  - [Groq Docs](https://console.groq.com/docs)
  - [OpenRouter Docs](https://openrouter.ai/docs)
  - [Ollama Docs](https://ollama.ai/docs) - For local model hosting

---

**Ready to explore AI behavioral anomalies at scale!** 🚀

