"""
AI API Key Validator
Supports: OpenAI, Claude (Anthropic), Gemini (Google), Azure OpenAI
"""

import os
import requests
from typing import Optional


def check_openai_key(api_key: str) -> tuple[bool, str]:
    """Validate OpenAI API Key"""
    url = "https://api.openai.com/v1/models"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return True, "Valid ✓"
        elif response.status_code == 401:
            return False, "Invalid - Authentication failed"
        else:
            return False, f"Failed - Status code: {response.status_code}"
    except requests.RequestException as e:
        return False, f"Request error: {str(e)}"


def check_claude_key(api_key: str) -> tuple[bool, str]:
    """Validate Claude (Anthropic) API Key"""
    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }
    data = {
        "model": "claude-3-haiku-20240307",
        "max_tokens": 1,
        "messages": [{"role": "user", "content": "hi"}]
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        if response.status_code == 200:
            return True, "Valid ✓"
        elif response.status_code == 401:
            return False, "Invalid - Authentication failed"
        elif response.status_code == 400:
            error_msg = response.json().get("error", {}).get("message", "")
            if "api_key" in error_msg.lower() or "authentication" in error_msg.lower():
                return False, "Invalid"
            return True, "Valid ✓"
        else:
            return False, f"Failed - Status code: {response.status_code}"
    except requests.RequestException as e:
        return False, f"Request error: {str(e)}"


def check_gemini_key(api_key: str) -> tuple[bool, str]:
    """Validate Google Gemini API Key"""
    url = f"https://generativelanguage.googleapis.com/v1/models?key={api_key}"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return True, "Valid ✓"
        elif response.status_code == 400:
            return False, "Invalid - Bad API key format"
        elif response.status_code == 403:
            return False, "Invalid - Permission denied or key disabled"
        else:
            return False, f"Failed - Status code: {response.status_code}"
    except requests.RequestException as e:
        return False, f"Request error: {str(e)}"


def check_azure_openai_key(api_key: str, endpoint: str, deployment: str = "gpt-35-turbo") -> tuple[bool, str]:
    """Validate Azure OpenAI API Key"""
    url = f"{endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-02-15-preview"
    headers = {
        "api-key": api_key,
        "Content-Type": "application/json"
    }
    data = {
        "messages": [{"role": "user", "content": "hi"}],
        "max_tokens": 1
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        if response.status_code == 200:
            return True, "Valid ✓"
        elif response.status_code == 401:
            return False, "Invalid - Authentication failed"
        elif response.status_code == 404:
            return False, "Failed - Deployment or endpoint not found"
        else:
            return False, f"Failed - Status code: {response.status_code}"
    except requests.RequestException as e:
        return False, f"Request error: {str(e)}"


def load_keys_from_file(filepath: str = "keys.txt") -> dict:
    """
    Load API keys from a text file.
    
    File format (one per line):
        openai=sk-xxx
        claude=sk-ant-xxx
        gemini=AIzaxxx
        azure_key=xxx
        azure_endpoint=https://xxx.openai.azure.com
    """
    keys = {
        "openai": "",
        "claude": "",
        "gemini": "",
        "azure_key": "",
        "azure_endpoint": ""
    }
    
    if not os.path.exists(filepath):
        return keys
    
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                key = key.strip().lower()
                value = value.strip()
                if key in keys:
                    keys[key] = value
    
    return keys


def main():
    print("=" * 50)
    print("AI API Key Validator")
    print("=" * 50)
    
    # Load keys from file or environment variables
    file_keys = load_keys_from_file("keys.txt")
    
    keys = {
        "openai": file_keys["openai"] or os.getenv("OPENAI_API_KEY", ""),
        "claude": file_keys["claude"] or os.getenv("ANTHROPIC_API_KEY", ""),
        "gemini": file_keys["gemini"] or os.getenv("GOOGLE_API_KEY", ""),
        "azure_key": file_keys["azure_key"] or os.getenv("AZURE_OPENAI_API_KEY", ""),
        "azure_endpoint": file_keys["azure_endpoint"] or os.getenv("AZURE_OPENAI_ENDPOINT", ""),
    }
    
    print("\n[Results]\n")
    
    # Check OpenAI
    if keys["openai"]:
        valid, msg = check_openai_key(keys["openai"])
        print(f"OpenAI:       {msg}")
    else:
        print("OpenAI:       Not configured")
    
    # Check Claude
    if keys["claude"]:
        valid, msg = check_claude_key(keys["claude"])
        print(f"Claude:       {msg}")
    else:
        print("Claude:       Not configured")
    
    # Check Gemini
    if keys["gemini"]:
        valid, msg = check_gemini_key(keys["gemini"])
        print(f"Gemini:       {msg}")
    else:
        print("Gemini:       Not configured")
    
    # Check Azure OpenAI
    if keys["azure_key"] and keys["azure_endpoint"]:
        valid, msg = check_azure_openai_key(keys["azure_key"], keys["azure_endpoint"])
        print(f"Azure OpenAI: {msg}")
    else:
        print("Azure OpenAI: Not configured")
    
    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
