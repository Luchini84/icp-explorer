# Installation Guide - ICP Explorer CLI

## 📦 Quick Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements-cli.txt
```

This installs:
- `click` - CLI framework
- `httpx` - Async HTTP client
- `python-dotenv` - Environment variable management

### Step 2: Verify Installation

```bash
python verify_cli.py
```

Expected output:
```
================================================================================
ICP EXPLORER CLI - INSTALLATION VERIFICATION
================================================================================

✅ Python Version: 3.11.x
✅ CLI framework                           
✅ HTTP client                             
✅ Environment loader (optional)           

================================================================================
CHECKING CLI STRUCTURE
================================================================================

✅ Main CLI tool                            
✅ Dependencies file                        
✅ Package setup file                       
✅ Main documentation                       
✅ Quick start guide                        
✅ Extraction summary                       

✅ Examples directory exists
   - compare_engines.py
   - test_all_models.sh
   - summarize_injections.py

================================================================================
CHECKING CLI COMMANDS
================================================================================

✅ experiments_cli module imports successfully
✅ CLI command group found

📋 Available Commands:
   - analyze
   - inject
   - batch-analyze
   - list-engines
   - setup-env

================================================================================
CHECKING ENVIRONMENT
================================================================================

⚠️  .env.template exists but .env not found
   Run: cp .env.template .env
   Then add your API keys

================================================================================
VERIFICATION SUMMARY
================================================================================

Python Version                : ✅ PASS
Dependencies                  : ✅ PASS
CLI Structure                 : ✅ PASS
CLI Commands                  : ✅ PASS
Environment                   : ❌ FAIL

================================================================================
```

### Step 3: Configure API Keys

```bash
# Generate environment template
python experiments_cli.py setup-env

# Copy and edit
cp .env.template .env

# Edit .env with your favorite editor
nano .env  # or vim, code, etc.
```

Add your API keys to `.env`:
```bash
# Diagnostic Engines (required)
KIMI_API_KEY=gsk_your_actual_key_here

# Simulation Engines (at least one required for injection tests)
MAI_API_KEY=sk-or-v1-your_actual_key_here
DEEPSEEK_R1_API_KEY=sk-or-v1-your_actual_key_here
# ... add more as needed

# Ollama Configuration (optional - for local models, no API key needed)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_CUSTOM_MODEL=llama3
```

**Note:** If you're using Ollama for local models, no API keys are required. Just make sure Ollama is running and you have the models pulled (`ollama pull llama3`).

### Step 4: Test the Installation

```bash
# List available engines
python experiments_cli.py list-engines

# Expected output should show ✅ for configured engines:
# 🔧 Diagnostic Engines:
#   ✅ kimi: moonshotai/kimi-k2-instruct-0905
#   ❌ kimi2: moonshotai/kimi-k2-instruct-0905  (no API key)
#   ...
```

### Step 5: Run Your First Analysis

```bash
# Create a test file
cat > test.html << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title></title>
    <meta charset="utf-8">
    <meta charset="utf-8">
</head>
<body>
    <img src="" alt="">
    <br><br><br>
</body>
</html>
EOF

# Analyze it
python experiments_cli.py analyze test.html

# Expected output:
# 🔍 Analyzing test.html with kimi...
# 📊 Phase 1/3: Detecting structural pathogens...
# ✅ Found 4 pathogens
# 💾 Results saved to: analysis_20251212_143022.json
```

## 🐛 Troubleshooting

### Issue: "No module named 'click'"

**Solution:**
```bash
pip install click httpx python-dotenv
```

### Issue: "API key not configured"

**Solution:**
```bash
# Check which engines need keys
python experiments_cli.py list-engines | grep "❌"

# Add missing keys to .env
echo "KIMI_API_KEY=your_key_here" >> .env
```

### Issue: Import errors or syntax errors

**Solution:**
```bash
# Verify Python version (need 3.8+)
python --version

# Test syntax
python -m py_compile experiments_cli.py

# If successful, should produce no output
```

### Issue: Rate limiting (429 errors)

**Solution:**
```bash
# Use a different engine
python experiments_cli.py analyze test.html --engine kimi2

# Or increase delays for batch
python experiments_cli.py batch-analyze corpus --delay 20
```

## 📚 Next Steps

Once installed:

1. **Read the documentation**
   ```bash
   cat README-CLI.md | less
   ```

2. **Follow the quick start**
   ```bash
   cat QUICKSTART-CLI.md | less
   ```

3. **Run example scripts**
   ```bash
   bash examples/test_all_models.sh
   ```

4. **Learn about the research**
   ```bash
   cat CLI-EXTRACTION-SUMMARY.md | less
   ```

## 🚀 Optional: Install as Package

For system-wide availability:

```bash
# Install in development mode
pip install -e .

# Now you can use 'icp-experiments' from anywhere
icp-experiments --help
icp-experiments analyze test.html
```

## 🦙 Optional: Setup Ollama for Local Models

Ollama allows you to run LLMs locally without API keys or rate limits. This is ideal for:
- Running experiments without API costs
- Testing without rate limiting concerns
- Privacy-sensitive experiments

### Install Ollama

```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows - download from https://ollama.ai/download
```

### Start Ollama and Pull Models

```bash
# Start Ollama server (runs in background)
ollama serve

# Pull models you want to use
ollama pull llama3        # For ollama_llama3 engine
ollama pull llama3.1      # For ollama_llama3_1 engine
ollama pull mistral       # For ollama_mistral engine
ollama pull codellama     # For ollama_codellama engine
ollama pull gemma2        # For ollama_gemma2 engine
ollama pull qwen2         # For ollama_qwen2 engine
ollama pull phi3          # For ollama_phi3 engine
```

### Verify Ollama Setup

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# List available engines (should show Ollama models)
python experiments_cli.py list-engines | grep ollama

# Test with a local model
python experiments_cli.py inject \
    --prompt "Test with local model" \
    --injection corrupted_html \
    --simulation-engine ollama_llama3 \
    --diagnostic-engine kimi
```

### Configure Custom Ollama Settings

```bash
# Use a different Ollama host (e.g., remote server)
export OLLAMA_BASE_URL=http://192.168.1.100:11434

# Use a custom model for ollama_custom engine
export OLLAMA_CUSTOM_MODEL=codellama:13b
```

## 🆘 Getting Help

- **Verification script**: Run `python verify_cli.py` anytime
- **Documentation**: All docs in Markdown files
- **Examples**: Check `examples/` directory
- **Issues**: [Your issue tracker]

## ✅ Installation Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements-cli.txt`)
- [ ] Verification passed (`python verify_cli.py`)
- [ ] API keys configured (`.env` file)
- [ ] Test analysis successful
- [ ] Documentation reviewed

---

**Ready to explore AI behavioral anomalies!** 🚀

