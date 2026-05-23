# Free AI Models Setup for Windsurf (Continue.dev)

## Quick Setup Guide

### Step 1: Install Ollama (Recommended - Completely Free)

1. **Download Ollama:**
   - Go to https://ollama.ai
   - Download for Windows
   - Install the application

2. **Start Ollama Server:**
   - Open Ollama application
   - It will start automatically in background
   - Or run in terminal: `ollama serve`

3. **Download Free Models:**
   Open Command Prompt and run:
   ```bash
   ollama pull codellama
   ollama pull mistral
   ollama pull llama3.2
   ollama pull phi3
   ollama pull deepseek-coder
   ```

4. **Verify Installation:**
   ```bash
   ollama list
   ```

### Step 2: Configuration File Location

**Windows:** `C:\Users\Shree Vinayak\.continue\config.json`

I've already created this file with Ollama configurations.

### Step 3: Alternative Free Options

#### Option A: Groq (Fast Free API)
1. Go to https://console.groq.com/keys
2. Create free account
3. Get API key
4. Add to config.json:
```json
{
  "title": "Llama 3.2 (Groq)",
  "provider": "openai",
  "model": "llama-3.2-3b-preview",
  "apiBase": "https://api.groq.com/openai/v1",
  "apiKey": "your-groq-key-here"
}
```

#### Option B: Hugging Face (Free Tier)
1. Go to https://huggingface.co/settings/tokens
2. Create free token
3. Add to config.json:
```json
{
  "title": "Mistral (HF)",
  "provider": "huggingface",
  "model": "mistralai/Mistral-7B-Instruct-v0.2",
  "apiKey": "your-hf-token-here"
}
```

#### Option C: Together AI (Free Credits)
1. Go to https://api.together.xyz/settings/api-keys
2. Sign up for free credits
3. Add to config.json:
```json
{
  "title": "Mistral (Together)",
  "provider": "together",
  "model": "mistralai/Mistral-7B-Instruct-v0.2",
  "apiKey": "your-together-key-here"
}
```

## Model Performance Comparison

| Model | Best For | Speed | Quality | Cost |
|-------|----------|-------|---------|------|
| **CodeLlama** | Coding | Medium | High | Free (Ollama) |
| **Mistral** | General Purpose | Fast | High | Free (Ollama) |
| **Llama 3.2** | Latest Model | Fast | Very High | Free (Ollama) |
| **Phi-3** | Lightweight | Very Fast | Good | Free (Ollama) |
| **DeepSeek Coder** | Coding | Fast | High | Free (Ollama) |

## Complete Configuration Example

Update your `C:\Users\Shree Vinayak\.continue\config.json`:

```json
{
  "models": [
    {
      "title": "CodeLlama (Ollama)",
      "provider": "ollama",
      "model": "codellama",
      "apiBase": "http://localhost:11434"
    },
    {
      "title": "Mistral (Ollama)",
      "provider": "ollama",
      "model": "mistral",
      "apiBase": "http://localhost:11434"
    },
    {
      "title": "Llama 3.2 (Ollama)",
      "provider": "ollama",
      "model": "llama3.2",
      "apiBase": "http://localhost:11434"
    },
    {
      "title": "Phi-3 (Ollama)",
      "provider": "ollama",
      "model": "phi3",
      "apiBase": "http://localhost:11434"
    },
    {
      "title": "DeepSeek Coder (Ollama)",
      "provider": "ollama",
      "model": "deepseek-coder",
      "apiBase": "http://localhost:11434"
    }
  ],
  "tabAutocompleteModel": {
    "title": "CodeLlama (Ollama)",
    "provider": "ollama",
    "model": "codellama",
    "apiBase": "http://localhost:11434"
  }
}
```

## How to Use in Windsurf

1. **Restart Windsurf** after configuration
2. **Open Continue.dev** sidebar (usually Ctrl+Shift+P, then "Continue")
3. **Select Model** from dropdown menu
4. **Start coding** with AI assistance

## Troubleshooting

### Ollama Not Starting
- Make sure Ollama application is running
- Check if port 11434 is available
- Try running `ollama serve` in terminal

### Model Not Showing in Windsurf
- Restart Windsurf completely
- Check config.json syntax (use JSON validator)
- Verify Ollama is running: `curl http://localhost:11434/api/tags`

### Slow Performance
- Use smaller models (Phi-3 for speed)
- Close other applications
- Ensure sufficient RAM (8GB+ recommended)

### Model Download Issues
- Check internet connection
- Try downloading one model at a time
- Use `ollama pull model-name --verbose` for details

## Recommended Setup for Your Project

For your Data Science Job Salaries project:

1. **Primary Model:** Llama 3.2 (best overall)
2. **Coding Assistant:** CodeLlama or DeepSeek Coder
3. **Quick Tasks:** Phi-3 (fastest)

## System Requirements

- **RAM:** 8GB minimum, 16GB recommended
- **Storage:** 10-20GB for models
- **CPU:** Modern multi-core processor
- **GPU:** Optional but helpful for faster inference

## Next Steps

1. Install Ollama
2. Download your preferred models
3. Restart Windsurf
4. Select model in Continue.dev
5. Start coding!

## Additional Resources

- Ollama Documentation: https://github.com/ollama/ollama
- Continue.dev Docs: https://docs.continue.dev
- Model Comparison: https://ollama.ai/library
