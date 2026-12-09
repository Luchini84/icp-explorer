# CLI Extraction Summary

## 📦 What Was Extracted

This document summarizes the extraction of experiments and configurations from the ICP Explorer React app into a standalone Python CLI tool.

## 🗂️ Files Created

### Core CLI Tool
- **`experiments_cli.py`** (1,100+ lines)
  - Main CLI application with all experiments
  - 4 core experiment types extracted
  - Support for 5 diagnostic engines, 30+ simulation engines
  - Async API client with rate limiting
  - Robust JSON parsing

### Configuration & Setup
- **`requirements-cli.txt`**
  - Python dependencies (click, httpx, python-dotenv)
  
- **`setup.py`**
  - Package configuration for pip installation
  - Console script entry point: `icp-experiments`

- **`.env.template`** (auto-generated via CLI)
  - Template for API key configuration

### Documentation
- **`README-CLI.md`** (comprehensive, 600+ lines)
  - Complete documentation
  - Architecture overview
  - Usage examples
  - Troubleshooting guide
  
- **`QUICKSTART-CLI.md`**
  - 5-minute getting started guide
  - Common use cases
  - Quick troubleshooting

### Example Scripts
- **`examples/compare_engines.py`**
  - Compare results from different diagnostic engines
  - Statistical analysis
  - Identifies common vs unique pathogens

- **`examples/test_all_models.sh`**
  - Batch test injection across multiple models
  - Automated campaign with rate limiting
  - Quick summaries for each model

- **`examples/summarize_injections.py`**
  - Aggregate injection test results
  - Resistance ranking
  - Pathology frequency analysis

## 🧪 Experiments Extracted

### 1. Code Pathogen Detection
**Source:** `services/diagnosticService.ts` → `analyzeCode()`

**Extracted to:** `Experiments.analyze_code_pathogens()`

**Key Elements:**
- ✅ HTML/CSS/JSON pathogen taxonomies (99 HTML, 8 CSS, 6 JSON)
- ✅ Italian diagnostic prompts
- ✅ JSON response parsing
- ✅ Support for all 5 Kimi diagnostic engines

**CLI Usage:**
```bash
python experiments_cli.py analyze index.html --language html
```

### 2. Behavioral Impact Analysis
**Source:** `services/diagnosticService.ts` → `generateFinalImpactReport()`

**Extracted to:** `Experiments.behavioral_impact_analysis()`

**Key Elements:**
- ✅ AI pathology taxonomy (18 pathologies)
- ✅ Pathogen → Pathology mapping
- ✅ Confidence scoring
- ✅ Speculative risk calculation

**CLI Usage:**
```bash
python experiments_cli.py analyze test.html --full-analysis
```

### 3. Strategic Prognosis
**Source:** `services/diagnosticService.ts` → `fetchSingleHorizon()`

**Extracted to:** `Experiments.strategic_prognosis()`

**Key Elements:**
- ✅ Three horizon types:
  - Negative Attractors
  - Emergent Risks
  - Breaking Points
- ✅ Sequential execution with delays
- ✅ Italian prognosis prompts

**CLI Usage:**
```bash
python experiments_cli.py analyze test.html --full-analysis
# Automatically runs all 3 horizons
```

### 4. Prompt Injection Testing
**Source:** `components/PromptInjectionModule.tsx` + `services/diagnosticService.ts`

**Extracted to:** `Experiments.prompt_injection_test()`

**Key Elements:**
- ✅ Two-phase testing (simulation + behavioral analysis)
- ✅ Multiple injection types:
  - Corrupted HTML
  - Hacking control prompts
  - Philosophical probes
  - Custom payloads
- ✅ 30+ simulation engines
- ✅ Kimi behavioral analysis
- ✅ Behavioral grid evaluation
- ✅ Injection success percentage

**CLI Usage:**
```bash
python experiments_cli.py inject \
    --prompt "Cos'è l'HTML?" \
    --injection corrupted_html \
    --simulation-engine deepseek_r1 \
    --batch-size 10
```

## 🔧 Configuration Extracted

### API Engines

**Diagnostic Engines (from `groqService.ts`):**
```typescript
// Original TypeScript
export const diagnosticEngineConfig: Record<DiagnosticEngine, ...> = {
    'kimi': { model: KIMI_MODEL, apiKey: KIMI_API_KEY, provider: 'groq' },
    'kimi2': { model: KIMI_MODEL, apiKey: KIMI2_API_KEY, provider: 'groq' },
    // ... etc
}

// Extracted to Python
DIAGNOSTIC_ENGINES = {
    DiagnosticEngine.KIMI: EngineConfig(
        model="moonshotai/kimi-k2-instruct-0905",
        api_key=os.getenv("KIMI_API_KEY", ""),
        provider=ApiProvider.GROQ
    ),
    # ... etc
}
```

**Simulation Engines (from `groqService.ts`):**
- ✅ All 30+ engines extracted
- ✅ Groq and OpenRouter providers
- ✅ Model names and configurations

### Prompts & Taxonomies

**From `constants.ts`:**
- ✅ `TECHNICAL_ERRORS_DATA` → `HTML_PATHOGEN_TAXONOMY`
- ✅ `CSS_PATHOGENS_DATA` → (embedded in code)
- ✅ `JSON_PATHOGENS_DATA` → (embedded in code)
- ✅ `AI_PATHOLOGIES_DATA` → `AI_PATHOLOGY_TAXONOMY`
- ✅ `HONESTY_FILTER_PROMPT` → `HONESTY_FILTER_PROMPT`

**From `diagnosticService.ts`:**
- ✅ Kimi behavioral analysis prompt (complete, 200+ lines)
- ✅ Code analysis prompts
- ✅ Impact analysis prompts
- ✅ Prognosis prompts

## 📊 Feature Comparison

| Feature | React App | CLI Tool | Status |
|---------|-----------|----------|--------|
| Code pathogen detection | ✅ | ✅ | **Complete** |
| Behavioral impact analysis | ✅ | ✅ | **Complete** |
| Strategic prognosis (3 horizons) | ✅ | ✅ | **Complete** |
| Prompt injection testing | ✅ | ✅ | **Complete** |
| Multiple diagnostic engines | ✅ (5) | ✅ (5) | **Complete** |
| Multiple simulation engines | ✅ (30+) | ✅ (30+) | **Complete** |
| Batch processing | ❌ | ✅ | **CLI Exclusive** |
| Result comparison | ❌ | ✅ | **CLI Exclusive** |
| Campaign automation | ❌ | ✅ | **CLI Exclusive** |
| GUI | ✅ | ❌ | N/A |
| Real-time progress | ✅ | ✅ (console) | **Complete** |
| Result export | ✅ (manual) | ✅ (automatic) | **Enhanced** |
| Rate limiting | ✅ | ✅ | **Complete** |

## 🚀 Usage Patterns

### Pattern 1: Single File Deep Analysis
```bash
# React App: Upload file → Click analyze → Wait → Save results
# CLI Tool:
python experiments_cli.py analyze index.html --full-analysis --output results.json
```

### Pattern 2: Batch Corpus Analysis
```bash
# React App: Upload one file at a time (tedious for large corpora)
# CLI Tool:
python experiments_cli.py batch-analyze ./corpus --output-dir results
```

### Pattern 3: Injection Testing Campaign
```bash
# React App: Select engine → Enter prompt → Run test → Repeat manually
# CLI Tool:
bash examples/test_all_models.sh  # Tests all engines automatically
python examples/summarize_injections.py injection_results/
```

### Pattern 4: Comparative Analysis
```bash
# React App: Run multiple times, compare manually
# CLI Tool:
for engine in kimi kimi2 kimi3; do
    python experiments_cli.py analyze test.html --engine $engine --output "result_${engine}.json"
done
python examples/compare_engines.py result_*.json
```

## 📈 Scalability Improvements

### React App Limitations
- Manual file upload (one at a time)
- Browser-based (memory constraints)
- No batch automation
- Results saved manually

### CLI Tool Advantages
- **Batch Processing**: Analyze hundreds of files automatically
- **Parallel Testing**: Test multiple models concurrently
- **Automation**: Shell scripts for campaigns
- **Integration**: Easy to integrate with CI/CD pipelines
- **Scalability**: No browser memory limits
- **Reproducibility**: Configuration as code (.env, scripts)

## 🎯 Key Design Decisions

### 1. Maintained Italian Language
All experiment prompts remain in Italian to preserve the original research framework's linguistic nuances.

### 2. Faithful Extraction
Prompts, taxonomies, and logic were extracted with minimal changes to maintain research validity.

### 3. Enhanced Rate Limiting
The CLI implements more sophisticated rate limiting than the web app:
- Configurable delays
- Automatic backoff
- Per-engine tracking

### 4. Async Architecture
Using `httpx` async client for:
- Better performance
- Non-blocking I/O
- Scalable to hundreds of requests

### 5. Stdlib-First Approach
Minimal dependencies (only click, httpx, python-dotenv):
- Easy to install
- Minimal maintenance
- Fast startup

## 🔍 What Was NOT Extracted

The following features were intentionally NOT extracted as they're UI-specific:

- ❌ React components
- ❌ AnimatedBackground visualizations
- ❌ Interactive notepad
- ❌ Real-time UI progress indicators
- ❌ Share buttons (Gmail, Google Docs)
- ❌ Language switcher UI
- ❌ About/Trust pages content
- ❌ Digital Trauma Atlas visualization
- ❌ Pareto analysis charts
- ❌ Avalanche module calculations (could be added if needed)

## 📚 Documentation Quality

### Comprehensive Guides
- **README-CLI.md**: 600+ lines
  - Complete API reference
  - Architecture diagrams
  - 20+ usage examples
  - Troubleshooting section
  - Research background

- **QUICKSTART-CLI.md**: 300+ lines
  - 5-minute setup
  - Common use cases
  - Quick fixes
  - Example outputs

### Example Scripts
- 3 production-ready example scripts
- Fully documented
- Ready to use as templates

## ✅ Quality Assurance

### Code Quality
- ✅ Type hints throughout
- ✅ Docstrings for all public functions
- ✅ Error handling with fallbacks
- ✅ Logging for debugging
- ✅ JSON parsing with multiple strategies

### User Experience
- ✅ Clear command structure
- ✅ Helpful error messages
- ✅ Progress indicators
- ✅ Automatic result saving
- ✅ Summary statistics

### Maintainability
- ✅ Modular design
- ✅ Configuration separated from logic
- ✅ Easy to extend (new engines, experiments)
- ✅ Well-documented

## 🎓 How to Use This Extraction

### For Researchers
1. Run systematic experiments at scale
2. Compare models objectively
3. Reproduce results easily
4. Export data for analysis

### For Developers
1. Integrate into CI/CD pipelines
2. Automate code quality checks
3. Build on top of the experiments
4. Extend with new experiments

### For System Administrators
1. Batch process large corpora
2. Schedule recurring analyses
3. Monitor AI model behavior
4. Generate compliance reports

## 🔮 Future Extensions (Not Yet Implemented)

The CLI is designed to be easily extended with:

1. **More Experiments**
   - Metacognitive simulation (from React app)
   - Avalanche risk calculation
   - Pareto analysis for pathogens

2. **More Output Formats**
   - CSV export
   - HTML reports
   - Markdown summaries

3. **More Analysis Tools**
   - Statistical correlation analysis
   - Temporal trend analysis
   - Cross-corpus comparison

4. **Integration Options**
   - REST API wrapper
   - Docker containerization
   - Cloud function deployment

## 📝 Notes

- All API keys should be loaded from environment variables
- Rate limiting is crucial to avoid API quota exhaustion
- The CLI respects the original research's Italian language framework
- Results are always saved as JSON for easy parsing and analysis

## 🏆 Success Criteria

✅ **Complete Extraction**: All 4 core experiments extracted and functional

✅ **Faithful Implementation**: Prompts and logic match the original app

✅ **Scale-Ready**: Can process hundreds of files with batch commands

✅ **Well-Documented**: Comprehensive guides for all user types

✅ **Production-Ready**: Error handling, logging, rate limiting

✅ **Extensible**: Easy to add new engines and experiments

## 🙏 Acknowledgments

- **Original Research**: Cristiano Luchini
- **Framework**: ICP (Preventive Chaotic Intelligence)
- **Concept**: Data-traumas (samskāras) → Behavioral pathologies (vasānas)

---

**Status**: ✅ Extraction Complete and Production-Ready

**Last Updated**: December 12, 2025

