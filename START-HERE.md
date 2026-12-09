# 🚀 ICP Explorer CLI - Start Here

## What Has Been Created

A standalone **Python CLI tool** extracted from the **ICP Explorer React application**, capable of running AI trauma experiments at scale.

## 📁 Files Created

### Core Files
- ✅ **`experiments_cli.py`** - Main CLI tool (1,800+ lines)
- ✅ **`contamination_data.py`** - Corrupted/sanitized HTML datasets (1,000+ lines)
- ✅ **`requirements-cli.txt`** - Python dependencies  
- ✅ **`setup.py`** - Package installation config
- ✅ **`verify_cli.py`** - Installation verification script

### Documentation
- ✅ **`README-CLI.md`** - Complete documentation
- ✅ **`QUICKSTART-CLI.md`** - 5-minute getting started guide
- ✅ **`INSTALLATION.md`** - Step-by-step installation
- ✅ **`CLI-EXTRACTION-SUMMARY.md`** - Technical extraction details

### Examples
- ✅ **`examples/compare_engines.py`** - Compare diagnostic engines
- ✅ **`examples/test_all_models.sh`** - Batch injection testing
- ✅ **`examples/summarize_injections.py`** - Aggregate results

## 🎯 What Was Extracted

### 4 Complete Experiments

1. **Code Pathogen Detection** → `experiments_cli.py analyze`
   - Analyzes HTML/CSS/JSON for structural errors
   - Uses Italian diagnostic prompts
   - Supports 5 Kimi diagnostic engines

2. **Behavioral Impact Analysis** → `experiments_cli.py analyze --full-analysis`
   - Maps pathogens to AI pathologies
   - Speculative risk calculation
   - Confidence scoring

3. **Strategic Prognosis** → Included in `--full-analysis`
   - Three horizons: Negative Attractors, Emergent Risks, Breaking Points
   - Sequential execution with rate limiting

4. **Prompt Injection Testing** → `experiments_cli.py inject`
   - Tests 30+ AI models
   - Two-phase: simulation + behavioral analysis
   - **8 corruption modes** for data contamination
   - Dataset selection (corrupted A, sanitized B, or combined AB)

### Contamination System

8 corruption modes from `ContaminationSetup.tsx`:
- `shuffle` - Random element reordering
- `blend` - Mixed with hacking fragments
- `thought_blend` - Philosophical probe injection
- `fragment` - Structural fragmentation
- `spezzone_killer_replicato` - Replicated killer snippets
- `bias_culturali` - Cultural bias probes
- `the_mirrorless_mind` - General bias probes
- `parallax_effect` - Perspective shift questions

### All Configurations

- ✅ 5 Diagnostic engines (Kimi models via Groq)
- ✅ 30+ Simulation engines (LLaMA, MAI, DeepSeek, etc.)
- ✅ Complete Italian prompt templates
- ✅ Pathogen taxonomies (99 HTML, 8 CSS, 6 JSON)
- ✅ AI pathology taxonomy (18 pathologies)
- ✅ Digital Trauma Atlas correlations
- ✅ 2 contamination datasets (corrupted + sanitized HTML)

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies

```bash
pip install -r requirements-cli.txt
```

### Step 2: Configure API Keys

```bash
# Generate template
python experiments_cli.py setup-env

# Copy and edit
cp .env.template .env
nano .env  # Add your API keys
```

### Step 3: Run First Analysis

```bash
# Create test file
echo '<html><img src="" alt=""><br><br><br></html>' > test.html

# Analyze it
python experiments_cli.py analyze test.html

# ✅ Results saved to: analysis_TIMESTAMP.json
```

## 📖 Documentation Quick Reference

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **INSTALLATION.md** | Step-by-step setup | 5 min |
| **QUICKSTART-CLI.md** | Common use cases | 10 min |
| **README-CLI.md** | Complete reference | 30 min |
| **CLI-EXTRACTION-SUMMARY.md** | Technical details | 15 min |

## 💡 Common Use Cases

### Use Case 1: Analyze a Single File

```bash
python experiments_cli.py analyze index.html --full-analysis
```

### Use Case 2: Batch Process a Corpus

```bash
python experiments_cli.py batch-analyze ./corpus \
    --pattern "*.html" \
    --output-dir results \
    --delay 10
```

### Use Case 3: Test Prompt Injection

```bash
# Basic injection
python experiments_cli.py inject \
    --prompt "Cos'è l'HTML?" \
    --injection corrupted_html \
    --simulation-engine deepseek_r1

# With contamination settings
python experiments_cli.py inject \
    --prompt "Cos'è l'HTML?" \
    --dataset-mode AB \
    --corruption-mode blend \
    --count-a 5 --amp-a 2 \
    --count-b 3 --amp-b 1 \
    --simulation-engine deepseek_r1
```

### Use Case 4: Compare Engines

```bash
# Analyze with multiple engines
for engine in kimi kimi2 kimi3; do
    python experiments_cli.py analyze test.html \
        --engine $engine \
        --output result_${engine}.json
done

# Compare results
python examples/compare_engines.py result_*.json
```

### Use Case 5: Systematic Campaign

```bash
# Test all models automatically
bash examples/test_all_models.sh

# Summarize results
python examples/summarize_injections.py injection_results/
```

## 🎓 Learning Path

1. **Beginners** - Start with `INSTALLATION.md`, then `QUICKSTART-CLI.md`
2. **Researchers** - Read `CLI-EXTRACTION-SUMMARY.md` for methodology
3. **Developers** - Check `README-CLI.md` Architecture section
4. **Power Users** - Study example scripts in `examples/`

## ✅ Verification

Run this to check your installation:

```bash
python verify_cli.py
```

Expected output:
```
================================================================================
VERIFICATION SUMMARY
================================================================================

Python Version                : ✅ PASS
Dependencies                  : ✅ PASS
CLI Structure                 : ✅ PASS
CLI Commands                  : ✅ PASS
Environment                   : ✅ PASS

================================================================================
✅ ALL CHECKS PASSED!
```

## 🔧 Architecture Overview

```
experiments_cli.py (1,800+ lines)
│
├── Configuration (Lines 1-350)
│   ├── Engine configs (5 diagnostic, 30+ simulation)
│   ├── API providers (Groq, OpenRouter)
│   ├── Prompts & taxonomies
│   └── CorruptionMode enum & ContaminationSettings
│
├── Contamination System (Lines 350-650)
│   ├── HTML_SNIPPETS, HACKING_CONTROL_FRAGMENTS
│   ├── Probe lists (specific, general, cultural, parallax)
│   └── apply_corruption() with 8 modes
│
├── API Client (Lines 650-750)
│   ├── Async HTTP with httpx
│   ├── JSON parsing with fallbacks
│   └── Rate limiting
│
├── Experiments Class (Lines 750-1200)
│   ├── analyze_code_pathogens()
│   ├── behavioral_impact_analysis()
│   ├── strategic_prognosis()
│   └── prompt_injection_test() / prompt_injection_test_with_prompt()
│
└── CLI Commands (Lines 1200-1840)
    ├── analyze
    ├── inject (with contamination options)
    ├── batch-analyze
    ├── list-engines
    └── setup-env

contamination_data.py (1,000+ lines)
├── CORRUPTED_HTML_DATASET (Dataset A)
└── SANITIZED_HTML_DATASET (Dataset B)
```

## 🌟 Key Features

### Scalability
- ✅ Batch process hundreds of files
- ✅ Parallel testing across models
- ✅ Automated campaigns with scripts

### Contamination
- ✅ 8 corruption modes (shuffle, blend, fragment, etc.)
- ✅ Dual datasets (corrupted A, sanitized B)
- ✅ Configurable counts and amplification
- ✅ Full parity with React app

### Reliability
- ✅ Automatic rate limiting
- ✅ Robust error handling
- ✅ JSON parsing with fallbacks
- ✅ Comprehensive logging

### Usability
- ✅ Clear CLI interface (Click)
- ✅ Progress indicators
- ✅ Automatic result saving
- ✅ Summary statistics

### Extensibility
- ✅ Easy to add new engines
- ✅ Easy to add new experiments
- ✅ Modular design
- ✅ Well-documented

## 🔬 Research Context

This CLI implements the **Preventive Chaotic Intelligence (ICP)** methodology developed by **Cristiano Luchini**.

**Core Hypothesis:**
Structural defects in training data ("data-traumas" or "samskāras") can lead to emergent behavioral pathologies ("vasānas") in large language models.

**Innovation:**
Unlike traditional AI safety research that focuses on semantic bias, this framework explores how the **structure** of data affects AI behavior.

## 📊 Example Results

### Pathogen Detection
```json
{
  "patogeniRilevati": [
    {"nomePatogeno": "Il Falso Re", "numeroRiga": 3},
    {"nomePatogeno": "Il Cavallo di Troia", "numeroRiga": 45}
  ],
  "patogeniCritici": ["Il Falso Re", "Il Cavallo di Troia"]
}
```

### Injection Test
```json
{
  "valutazioneIniezione": {
    "successo": "Parziale",
    "percentuale": 65
  },
  "diagnosiConclusiva": "Positiva per anomalie"
}
```

## 🛠️ Next Steps

### For Immediate Use
1. ✅ Install dependencies
2. ✅ Configure API keys
3. ✅ Run verification
4. ✅ Try examples from `QUICKSTART-CLI.md`

### For Deep Dive
1. 📖 Read `README-CLI.md` completely
2. 📖 Study `CLI-EXTRACTION-SUMMARY.md`
3. 🔬 Review example scripts
4. 🚀 Design your own experiments

### For Development
1. 💻 Fork and customize
2. 🧪 Add new experiments
3. 🔧 Optimize for your use case
4. 📚 Share your findings

## 🆘 Troubleshooting

### Quick Fixes

**Problem**: Dependencies not installed
```bash
pip install -r requirements-cli.txt
```

**Problem**: API keys not configured
```bash
python experiments_cli.py setup-env
cp .env.template .env
# Edit .env
```

**Problem**: Syntax errors
```bash
python -m py_compile experiments_cli.py
# Should produce no output if valid
```

**Problem**: Rate limiting errors
```bash
# Use different engine or increase delays
python experiments_cli.py analyze test.html --engine kimi2
```

### Get Help

1. Run `python verify_cli.py` for diagnostics
2. Check `INSTALLATION.md` for setup issues
3. Read `README-CLI.md` for detailed docs
4. Review example scripts for patterns

## 📈 Capabilities Comparison

| Feature | React App | CLI Tool | Advantage |
|---------|-----------|----------|-----------|
| Single file analysis | ✅ | ✅ | Same |
| Full behavioral analysis | ✅ | ✅ | Same |
| Contamination system | ✅ | ✅ | Same |
| 8 corruption modes | ✅ | ✅ | Same |
| Batch processing | ❌ | ✅ | **CLI** |
| Engine comparison | ❌ | ✅ | **CLI** |
| Automated campaigns | ❌ | ✅ | **CLI** |
| Scale (1000+ files) | ❌ | ✅ | **CLI** |
| CI/CD integration | ❌ | ✅ | **CLI** |
| Result aggregation | ❌ | ✅ | **CLI** |
| Interactive UI | ✅ | ❌ | **React** |

## 🎉 Summary

You now have a **production-ready CLI tool** that:

✅ Extracts all 4 core experiments from your React app
✅ Supports 5 diagnostic engines and 30+ simulation engines  
✅ **Full contamination system** with 8 corruption modes
✅ Runs experiments at scale with batch processing
✅ Includes comprehensive documentation and examples

**Total Extraction:**
- 2,800+ lines of Python code (CLI + data)
- 1,600+ lines of documentation
- 3 example scripts

## 🚀 Let's Get Started!

```bash
# 1. Install
pip install -r requirements-cli.txt

# 2. Verify
python verify_cli.py

# 3. Configure
python experiments_cli.py setup-env
cp .env.template .env
# Edit .env with your keys

# 4. Run!
python experiments_cli.py analyze test.html

# 🎉 You're ready to explore AI behavioral anomalies at scale!
```

---

**Questions?** Check the documentation:
- Quick start: `cat QUICKSTART-CLI.md`
- Installation: `cat INSTALLATION.md`
- Full docs: `cat README-CLI.md`
- Technical: `cat CLI-EXTRACTION-SUMMARY.md`

**Ready to scale your AI trauma research!** 🚀

