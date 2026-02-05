# AI API Key Validator

A simple Python script to validate API keys for popular AI services.

## Supported Services

- **OpenAI** (GPT-3.5, GPT-4)
- **Claude** (Anthropic)
- **Gemini** (Google)
- **Azure OpenAI**

## Installation

```bash
pip install requests
```

## Usage

### Option 1: Using a keys file (Recommended)

1. Copy the example file:
```bash
cp keys.txt.example keys.txt
```

2. Edit `keys.txt` with your API keys:
```
openai=sk-your-openai-key-here
claude=sk-ant-your-claude-key-here
gemini=AIza-your-gemini-key-here
azure_key=your-azure-openai-key-here
azure_endpoint=https://your-resource.openai.azure.com
```

3. Run the script:
```bash
python check_api_keys.py
```

### Option 2: Using environment variables

```bash
# Linux/macOS
export OPENAI_API_KEY=sk-xxx
export ANTHROPIC_API_KEY=sk-ant-xxx
export GOOGLE_API_KEY=AIzaxxx

# Windows CMD
set OPENAI_API_KEY=sk-xxx
set ANTHROPIC_API_KEY=sk-ant-xxx
set GOOGLE_API_KEY=AIzaxxx

# Run
python check_api_keys.py
```

## Output Example

```
==================================================
AI API Key Validator
==================================================

[Results]

OpenAI:       Valid ✓
Claude:       Valid ✓
Gemini:       Invalid - Permission denied or key disabled
Azure OpenAI: Not configured

==================================================
```

## Security Notes

- Never commit `keys.txt` to version control
- Add `keys.txt` to your `.gitignore`
- The example file `keys.txt.example` is safe to commit

## License

MIT
