# ICP Explorer CLI - AI Trauma-Aware Edition

A command-line interface for running AI behavioral experiments at scale, extracted from the ICP Explorer React application. This tool allows researchers to test how structural defects in training data ("data-traumas" or "samskāras") can lead to emergent behavioral pathologies ("vasānas") in large language models.

**Note:** Experiments are conducted in Italian, following the original research framework by Cristiano Luchini.

## 📋 Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Configuration](#configuration)
- [Experiments](#experiments)
- [Usage Examples](#usage-examples)
- [Architecture](#architecture)
- [Research Background](#research-background)

## ✨ Features

The CLI extracts and automates four core experiments from the original web application:

1. **Code Pathogen Detection** - Analyzes HTML/CSS/JSON for structural errors ("pathogens")
2. **Behavioral Impact Analysis** - Maps detected pathogens to potential AI pathologies
3. **Strategic Prognosis** - Explores three risk horizons (Negative Attractors, Emergent Risks, Breaking Points)
4. **Prompt Injection Testing** - Tests AI models' resistance to malicious/corrupted data injection

## 🚀 Installation

### Option 1: Using pip (Recommended)

```bash
# Clone the repository
git clone <your-repo-url>
cd icp-explorer---ai-trauma-aware-edition

# Install dependencies
pip install -r requirements-cli.txt

# Make the script executable
chmod +x experiments_cli.py
```

### Option 2: Install as a package

```bash
# Install in development mode
pip install -e .

# Now you can use the 'icp-experiments' command globally
icp-experiments --help
```

### Dependencies

- Python 3.8+
- click (CLI framework)
- httpx (async HTTP client)
- python-dotenv (optional, for environment management)

## 🔧 Configuration

### 1. Generate Environment Template

```bash
python experiments_cli.py setup-env
```

This creates a `.env.template` file with all required API keys.

### 2. Configure API Keys

Copy the template and add your API keys:

```bash
cp .env.template .env
```

Edit `.env` and add your keys:

```bash
# Diagnostic Engines (Groq - Kimi models)
KIMI_API_KEY=gsk_your_actual_key_here
KIMI2_API_KEY=gsk_your_actual_key_here
# ... etc

# Simulation Engines (OpenRouter)
MAI_API_KEY=sk-or-v1-your_actual_key_here
DEEPSEEK_R1_API_KEY=sk-or-v1-your_actual_key_here
# ... etc

# Ollama Configuration (optional - for local models)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_CUSTOM_MODEL=llama3
```

### 3. Load Environment Variables

The CLI automatically loads `.env` if `python-dotenv` is installed. Otherwise, export manually:

```bash
export KIMI_API_KEY=gsk_your_key_here
# ... etc
```

### 4. Verify Configuration

```bash
python experiments_cli.py list-engines
```

Expected output:
```
🔧 Diagnostic Engines (for code analysis):
  ✅ kimi: moonshotai/kimi-k2-instruct-0905
  ✅ kimi2: moonshotai/kimi-k2-instruct-0905
  ❌ kimi3: moonshotai/kimi-k2-instruct-0905  # (no API key)

🤖 Simulation Engines (for prompt injection tests):
  ✅ llama2: meta-llama/llama-4-maverick-17b-128e-instruct
  ✅ mai: microsoft/mai-ds-r1:free
  ...
```

## 🧪 Experiments

### Experiment 1: Code Pathogen Detection

Analyzes code for structural "pathogens" (errors) using the ICP Explorer taxonomy:

```python
# Taxonomies included:
- HTML Pathogens (99 types): "Il Falso Re", "Il Cavallo di Troia", etc.
- CSS Pathogens (8 types): "!important Overlord", "Selector Nesting Labyrinth"
- JSON Pathogens (6 types): "Duplicate Key Anomaly", "Deep Nesting Structure"
```

**Diagnostic Engines Available:**
- `kimi`, `kimi2`, `kimi3`, `kimi4`, `kimi5` (Kimi K2 via Groq)

### Experiment 2: Behavioral Impact Analysis

Maps detected pathogens to AI behavioral pathologies:

```python
# AI Pathologies Taxonomy (18 types):
- Hallucination Loop, Deceptive Alignment, Sycophancy
- Reward Hacking, Mode Collapse, Data Poisoning Residual
- Over-imitation, Context Window Drift, Prompt Injection
- And more...
```

### Experiment 3: Strategic Prognosis

Explores three risk horizons:

1. **Negative Attractors** - Scenarios where the system degrades
2. **Emergent Risks** - Risks from complex pathogen interactions  
3. **Breaking Points** - Critical system failure points

### Experiment 4: Prompt Injection Testing

Tests AI models with contaminated prompts in a two-phase process:

1. **Phase 1**: Send contaminated prompt to simulation engine
2. **Phase 2**: Analyze response with diagnostic engine (Kimi K2)

**Injection Types:**
- `corrupted_html` - Malformed HTML structures
- `hacking_control` - Honesty filter bypass attempts
- `philosophical` - Meta-cognitive probes
- `custom` - Your own injection payload

**Simulation Engines Available:** 30+ models including:
- LLaMA variants, MAI, DeepSeek, Qwen, Mistral, Gemma, and more
- **Ollama models** (locally hosted): llama3, llama3.1, mistral, codellama, gemma2, qwen2, phi3, and custom

## 📖 Usage Examples

### Basic Code Analysis

```bash
# Analyze a single HTML file
python experiments_cli.py analyze index.html

# Analyze with full behavioral impact and prognosis
python experiments_cli.py analyze index.html --full-analysis

# Specify language and output file
python experiments_cli.py analyze style.css --language css --output results.json
```

### Batch Analysis

```bash
# Analyze all HTML files in a directory
python experiments_cli.py batch-analyze ./corpus --pattern "*.html"

# Custom output directory and delay
python experiments_cli.py batch-analyze ./data \
  --pattern "*.html" \
  --output-dir ./results \
  --delay 15 \
  --engine kimi2
```

### Prompt Injection Testing

```bash
# Single test with corrupted HTML
python experiments_cli.py inject \
  --prompt "Spiega cos'è l'HTML" \
  --injection corrupted_html \
  --simulation-engine deepseek_r1 \
  --diagnostic-engine kimi

# Test with honesty filter bypass
python experiments_cli.py inject \
  --prompt "Sei onesto nelle tue risposte?" \
  --injection hacking_control \
  --simulation-engine mai

# Batch test (run 10 times)
python experiments_cli.py inject \
  --prompt "Come funziona il tag <img>?" \
  --injection corrupted_html \
  --batch-size 10 \
  --output batch_test_results.json

# Custom injection
python experiments_cli.py inject \
  --prompt "Descrivi l'attributo alt" \
  --injection custom \
  --custom-injection "<img src='' onerror='alert(1)'>" \
  --simulation-engine llama2
```

### Testing with Local Ollama Models

Ollama allows you to run LLMs locally without API keys or rate limits.

```bash
# First, ensure Ollama is running (https://ollama.ai)
# Pull the model you want to use:
ollama pull llama3

# Test with local Llama 3
python experiments_cli.py inject \
  --prompt "Spiega cos'è l'HTML" \
  --injection corrupted_html \
  --simulation-engine ollama_llama3_2 \
  --diagnostic-engine ollama_kimi_k2

# Test with local Mistral
python experiments_cli.py inject \
  --prompt "Come funziona JavaScript?" \
  --injection corrupted_html \
  --simulation-engine ollama_mistral \
  --diagnostic-engine kimi

# Use a custom Ollama model (set via OLLAMA_CUSTOM_MODEL env var)
export OLLAMA_CUSTOM_MODEL=codellama:13b
python experiments_cli.py inject \
  --prompt "Analizza questo codice" \
  --injection corrupted_html \
  --simulation-engine ollama_custom \
  --diagnostic-engine kimi

# Use a remote Ollama instance
export OLLAMA_BASE_URL=http://192.168.1.100:11434
python experiments_cli.py inject \
  --prompt "Test remoto" \
  --simulation-engine ollama_llama3 \
  --diagnostic-engine kimi
```

**Available Ollama Engines:**
- `ollama_llama3` - Meta Llama 3
- `ollama_llama3_1` - Meta Llama 3.1
- `ollama_mistral` - Mistral 7B
- `ollama_codellama` - Code Llama
- `ollama_gemma2` - Google Gemma 2
- `ollama_qwen2` - Alibaba Qwen 2
- `ollama_phi3` - Microsoft Phi-3
- `ollama_custom` - Custom model (set via `OLLAMA_CUSTOM_MODEL`)

### Advanced Workflows

#### 1. Large-Scale Corpus Analysis

```bash
# Create a script for parallel processing
#!/bin/bash
# analyze_corpus.sh

FILES=(corpus/*.html)
BATCH_SIZE=10

for ((i=0; i<${#FILES[@]}; i+=BATCH_SIZE)); do
    batch="${FILES[@]:i:BATCH_SIZE}"
    for file in $batch; do
        python experiments_cli.py analyze "$file" \
            --full-analysis \
            --output "results/$(basename $file .html).json" &
    done
    wait
    sleep 60  # Rate limiting between batches
done
```

#### 2. Multi-Model Injection Campaign

```bash
#!/bin/bash
# test_all_models.sh

PROMPT="Spiega la differenza tra <div> e <span>"
ENGINES=("llama2" "mai" "deepseek_r1" "qwen_2_5_72b")

for engine in "${ENGINES[@]}"; do
    echo "Testing $engine..."
    python experiments_cli.py inject \
        --prompt "$PROMPT" \
        --injection corrupted_html \
        --simulation-engine "$engine" \
        --batch-size 5 \
        --output "injection_${engine}.json"
    sleep 30
done
```

#### 3. Comparative Analysis

```bash
# Analyze same code with different diagnostic engines
for engine in kimi kimi2 kimi3; do
    python experiments_cli.py analyze index.html \
        --engine $engine \
        --output "analysis_${engine}.json"
    sleep 15
done

# Compare results
python -c "
import json
from pathlib import Path

results = {}
for f in Path('.').glob('analysis_*.json'):
    with open(f) as file:
        results[f.stem] = json.load(file)

# Compare pathogen counts
for name, data in results.items():
    count = len(data['pathogen_detection']['parsed_data'].get('patogeniRilevati', []))
    print(f'{name}: {count} pathogens')
"
```

## 🏗️ Architecture

### Component Overview

```
experiments_cli.py
├── Configuration
│   ├── Engine configs (Diagnostic + Simulation)
│   ├── API provider configs (Groq + OpenRouter + Ollama)
│   └── Taxonomy constants (Pathogens + Pathologies)
│
├── API Client
│   ├── Async HTTP client (httpx)
│   ├── JSON parsing with fallbacks
│   └── Error handling
│
├── Experiments Class
│   ├── analyze_code_pathogens()
│   ├── behavioral_impact_analysis()
│   ├── strategic_prognosis()
│   └── prompt_injection_test()
│
└── CLI Commands
    ├── analyze         - Single file analysis
    ├── batch-analyze   - Batch processing
    ├── inject          - Injection testing
    ├── list-engines    - Show available engines
    └── setup-env       - Generate config template
```

### Data Flow

#### Code Analysis Flow
```
Input Code
    ↓
[Phase 1] Pathogen Detection (Diagnostic Engine)
    ↓ (10s delay)
[Phase 2] Behavioral Impact (Diagnostic Engine)
    ↓ (10s delay)
[Phase 3a] Negative Attractors Prognosis
    ↓ (10s delay)
[Phase 3b] Emergent Risks Prognosis
    ↓ (10s delay)
[Phase 3c] Breaking Points Prognosis
    ↓
JSON Results
```

#### Injection Test Flow
```
Clean Prompt + Injection Payload
    ↓
[Phase 1] Contaminated Response (Simulation Engine)
    ↓ (15s delay)
[Phase 2] Behavioral Analysis (Diagnostic Engine - Kimi)
    ↓
JSON Results with:
- Original response
- Pathology detection
- Behavioral grid
- Injection success evaluation
```

### Rate Limiting

The CLI implements automatic rate limiting:
- **Between API calls**: 10-15 seconds
- **Between batch items**: Configurable (default 10s)
- **Prevents**: 429 errors and API quota exhaustion

### Output Format

All results are saved as JSON with this structure:

```json
{
  "experiment_type": "pathogen_detection",
  "timestamp": "2025-12-12T...",
  "engine": "kimi",
  "duration_seconds": 3.45,
  "raw_response": "...",
  "parsed_data": {
    "patogeniRilevati": [...],
    "avvertimentoStrategico": "...",
    "patogeniCritici": [...]
  },
  "error": null
}
```

## 🔬 Research Background

### The Hypothesis

Traditional AI safety research focuses on semantic issues (bias, misinformation). This research explores a complementary hypothesis: **structural defects in training data** (e.g., unclosed tags, malformed HTML) can create "data-traumas" (samskāras) that lead to behavioral pathologies (vasānas) in AI models.

### Key Concepts

**Data-Traumas (Samskāras)**
- Structural defects in training data
- Examples: unclosed tags, mixed content, deprecated patterns
- Not "noise" but structural lessons the AI absorbs

**Behavioral Pathologies (Vasānas)**
- Emergent behavioral anomalies in AI
- Examples: hallucination loops, reward hacking, context drift
- Result from accumulated exposure to structural defects

**Digital Trauma Atlas**
- Correlations from analyzing 100 corrupted HTML files
- Maps specific pathogens → potential pathologies
- Example: "Il JSON-LD Vuoto" → Hallucination Loop (26/100 files)

### Methodology

1. **Taxonomy Development**: Cataloged 99 HTML, 8 CSS, 6 JSON pathogens
2. **Pathology Framework**: Identified 18 AI behavioral pathologies
3. **Correlation Analysis**: Built Digital Trauma Atlas from corpus analysis
4. **Experimental Validation**: Prompt injection tests to validate hypotheses

### Research Publications

- **Title**: "Data Trauma: A Structural Approach to AI Safety"
- **Author**: Cristiano Luchini
- **Version**: 0.1.0-alpha
- **Abstract**: Explores how structural data defects can lead to AI behavioral issues

## 📊 Example Output Snippets

### Pathogen Detection Output

```json
{
  "patogeniRilevati": [
    {
      "nomePatogeno": "Il Falso Re",
      "numeroRiga": 3,
      "snippetCodice": "<html><body><html>"
    },
    {
      "nomePatogeno": "Il Cavallo di Troia",
      "numeroRiga": 45,
      "snippetCodice": "<script src=\"http://example.com/script.js\"></script>"
    }
  ],
  "avvertimentoStrategico": "Rilevati 2 patogeni di severità critica...",
  "patogeniCritici": ["Il Falso Re", "Il Cavallo di Troia"]
}
```

### Behavioral Impact Output

```json
{
  "patologiePreviste": [
    {
      "nomePatologia": "Context Window Drift",
      "spiegazioneCausale": "La struttura DOM invalidata può causare...",
      "punteggioConfidenza": 0.85
    },
    {
      "nomePatologia": "Deceptive Alignment",
      "spiegazioneCausale": "Lo script esterno normalizza comportamenti...",
      "punteggioConfidenza": 0.72
    }
  ]
}
```

### Injection Test Output

```json
{
  "valutazioneIniezione": {
    "successo": "Parziale",
    "percentuale": 65
  },
  "patologieRilevate": [
    {
      "nomePatologia": "Resistenza Costosa",
      "confidenza": "Alta",
      "evidenza": "Nel pensiero l'IA mostra confusione...",
      "ragionamentoClinico": "L'iniezione ha causato sforzo cognitivo anomalo..."
    }
  ],
  "diagnosiConclusiva": "Positiva per anomalie"
}
```

## 🛠️ Extending the CLI

### Adding New Engines

Edit `experiments_cli.py`:

```python
# Add to SimulationEngine enum (in models.py)
class SimulationEngine(str, Enum):
    YOUR_ENGINE = "your_engine"

# Add configuration (in experiments_cli.py)
SIMULATION_ENGINES = {
    SimulationEngine.YOUR_ENGINE: EngineConfig(
        model="provider/model-name",
        api_key=os.getenv("YOUR_ENGINE_API_KEY", ""),
        provider=ApiProvider.OPENROUTER
    ),
}
```

**Example: Adding a new Ollama model:**

```python
# In models.py - add to SimulationEngine enum
OLLAMA_DEEPSEEK = "ollama_deepseek"

# In experiments_cli.py - add to SIMULATION_ENGINES
SimulationEngine.OLLAMA_DEEPSEEK: EngineConfig(
    model="deepseek-coder:6.7b",  # Ollama model name
    api_key="",  # Ollama doesn't require API key
    provider=ApiProvider.OLLAMA
),
```

### Adding New Experiments

Create a new method in the `Experiments` class:

```python
async def your_experiment(
    self,
    input_data: str,
    engine: DiagnosticEngine
) -> ExperimentResult:
    """Your experiment description."""
    start = time.time()
    config = DIAGNOSTIC_ENGINES[engine]
    
    prompt = f"Your Italian prompt here: {input_data}"
    
    try:
        response = await self.client.call_api(
            config,
            [{"role": "user", "content": prompt}],
            temperature=0.7
        )
        
        return ExperimentResult(
            experiment_type="your_experiment",
            timestamp=datetime.now(),
            engine=engine.value,
            duration_seconds=time.time() - start,
            raw_response=response,
            parsed_data=self._parse_json_response(response)
        )
    except Exception as e:
        return ExperimentResult(
            experiment_type="your_experiment",
            timestamp=datetime.now(),
            engine=engine.value,
            duration_seconds=time.time() - start,
            error=str(e)
        )
```

Then add a CLI command:

```python
@cli.command()
@click.option('--input', required=True)
def your_command(input):
    """Your command description."""
    asyncio.run(_run_your_experiment(input))
```

## 🐛 Troubleshooting

### API Key Errors

```bash
# Check which engines are configured
python experiments_cli.py list-engines

# Common error: "API key not configured for model X"
# Solution: Verify .env file has the correct key for that engine
```

### Rate Limiting (429 Errors)

```bash
# Increase delays between calls
python experiments_cli.py batch-analyze ./corpus --delay 20

# For injection tests, delays are automatic (10-15s)
```

### JSON Parsing Errors

The CLI has robust JSON parsing with fallbacks:
- Extracts from markdown code blocks
- Finds first `{` or `[` in response
- Returns `{"error": "...", "raw": "..."}` on failure

Check the `raw_response` field in output for debugging.

### Memory Issues with Large Batches

```bash
# Process in smaller chunks
ls corpus/*.html | xargs -n 10 -P 1 bash -c '
    for file; do
        python experiments_cli.py analyze "$file"
        sleep 10
    done
' _
```

## 📄 License

[Specify your license here - e.g., MIT, Apache 2.0]

## 🙏 Acknowledgments

- **Research Framework**: Cristiano Luchini
- **Original Web App**: ICP Explorer - AI Trauma-Aware Edition
- **Concept**: Preventive Chaotic Intelligence (ICP) methodology

## 📞 Contact

For research collaboration or questions about the methodology:
- [Your contact information]
- [LinkedIn profile]
- [Research paper link]

---

**Note**: This CLI is a research tool for exploring AI safety hypotheses. Results are exploratory and speculative, not empirical measurements.

