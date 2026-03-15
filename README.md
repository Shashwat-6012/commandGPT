# commandGPT

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Talk to your PowerShell in natural language.**

commandGPT is a lightweight AI-powered agent that sits on your PowerShell, allowing you to execute commands using simple, natural language queries. No more memorizing complex command syntax—just describe what you want to do, and commandGPT will translate it into the appropriate PowerShell commands.

## 🚀 Features

- **Natural Language Interface**: Execute PowerShell commands using plain English
- **Real-time Command Translation**: Converts your requests into proper PowerShell syntax
- **Safe Execution**: Built-in safeguards to prevent harmful commands
- **Interactive Mode**: Continuous conversation with your shell
- **Command History**: Track and review executed commands
- **Cross-platform**: Works on Windows, Linux, and macOS

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- PowerShell (Windows PowerShell or PowerShell Core)
- OpenAI API key (or compatible LLM service)

### Install from source
```bash
git clone https://github.com/yourusername/commandgpt.git
cd commandgpt
pip install -r requirements.txt
```

### Quick Setup
1. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```
2. Run commandGPT:
   ```bash
   python -m src.main
   ```

## 🎯 Usage

### Basic Commands

Start commandGPT and begin chatting with your shell:

```bash
$ python -m src.main
commandGPT initialized. Type 'exit' to quit.

> Show me all files in this directory
# Executing: Get-ChildItem

> Create a new folder called "projects"
# Executing: New-Item -ItemType Directory -Name "projects"

> Find all Python files larger than 1MB
# Executing: Get-ChildItem -Filter "*.py" -Recurse | Where-Object {$_.Length -gt 1MB}

> What's my current location?
# Executing: Get-Location
```

### Example Interactions

| Your Request | Generated Command |
|--------------|-------------------|
| "List all running processes" | `Get-Process` |
| "Show disk usage" | `Get-WmiObject -Class Win32_LogicalDisk` |
| "Kill process with name chrome" | `Stop-Process -Name chrome` |
| "Create backup of this folder" | `Copy-Item -Recurse . ./backup` |
| "Show network connections" | `Get-NetTCPConnection` |

## ⚙️ Configuration

Create a `config.yaml` file to customize commandGPT:

```yaml
# AI Model Configuration
model:
  provider: "openai"  # openai, anthropic, local
  model_name: "gpt-3.5-turbo"
  temperature: 0.1

# Safety Settings
safety:
  confirm_destructive: true
  blocked_commands: ["rm -rf", "del /f", "format"]
  dry_run: false

# Interface
interface:
  show_commands: true
  colored_output: true
  auto_execute: false
```

## 🛡️ Safety

commandGPT includes several safety features:

- **Command Confirmation**: Prompts for confirmation before executing potentially destructive commands
- **Blocked Commands**: Maintains a list of dangerous commands that won't be executed
- **Dry Run Mode**: See what commands would be executed without actually running them
- **Command Validation**: Checks command syntax before execution

## 🏗️ How It Works

1. **Input Processing**: Your natural language request is processed and analyzed
2. **Command Generation**: AI model translates the request into appropriate PowerShell commands
3. **Safety Check**: Generated commands are validated against safety rules
4. **Execution**: Commands are executed in your PowerShell environment
5. **Output Display**: Results are formatted and displayed in a user-friendly way

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/commandgpt.git
cd commandgpt

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/
```

## 🗺️ Roadmap

- [ ] Support for more AI providers (Anthropic, LocalAI)
- [ ] Command suggestions and auto-completion
- [ ] Shell script generation
- [ ] Plugin system for custom commands
- [ ] Web interface
- [ ] Mobile app companion

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

commandGPT is a powerful tool that can execute system commands. Always review generated commands before execution, especially in production environments. Use at your own risk.

## 🙏 Acknowledgments

- OpenAI for providing the language models
- The PowerShell team for creating such a powerful shell environment
- All contributors who help make commandGPT better

---

**Made with ❤️ for developers who want to work smarter, not harder.**