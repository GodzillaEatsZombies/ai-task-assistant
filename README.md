# 🤖 AI Task Assistant

An intelligent Python CLI tool that uses OpenAI's GPT API to automatically categorize and organize tasks from natural language input.

## 📋 Overview

AI Task Assistant takes your unstructured task descriptions and uses AI to intelligently:
- Extract individual tasks from text
- Categorize them (work, personal, health, finance, etc.)
- Assign priority levels (high, medium, low)
- Estimate time requirements (quick, medium, long)
- Provide context and explanations
- Save results as structured JSON

## ✨ Features

- 🧠 **AI-Powered Analysis** - Uses GPT-4o-mini for intelligent task understanding
- 📊 **Smart Categorization** - Automatically sorts tasks into work/personal categories
- 🎯 **Priority Detection** - Identifies task urgency from natural language cues
- ⏱️ **Time Estimation** - Estimates how long each task will take
- 💾 **JSON Export** - Saves results in structured format for easy integration
- 🎨 **Beautiful CLI Output** - Clean, formatted terminal display
- 🔄 **Interactive Mode** - Process multiple task sets in one session

## 🛠️ Tech Stack

- **Python 3.11+** - Core programming language
- **OpenAI API** - GPT-4o-mini for task analysis
- **python-dotenv** - Environment variable management
- **Standard Library** - json, datetime, os, sys, typing

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Setup Steps

1. **Clone or download the project**
```bash
   cd AITaskAssistant
```

2. **Create virtual environment**
```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
   pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
   cp .env.example .env
```
   
   Edit `.env` and add your OpenAI API key:
```env
   OPENAI_API_KEY=sk-your-actual-api-key-here
```

## 🚀 Usage

### Basic Usage

Run the assistant:
```bash
python task_assistant.py
```

### Example Session
```
===========================================================
🤖 AI TASK ASSISTANT
===========================================================
Powered by OpenAI GPT-4o-mini

Enter your tasks (type 'quit' to exit):
Example: 'Book dentist appointment and submit quarterly report'

📝 Your tasks: Book dentist appointment and submit quarterly report

🤖 Analyzing your tasks with AI...

============================================================
📋 TASK ANALYSIS RESULTS
============================================================

📊 Summary: Two tasks identified - one personal health appointment 
            and one work-related submission
📈 Total Tasks Found: 2

💼 WORK TASKS (1):
   • Submit quarterly report

🏠 PERSONAL TASKS (1):
   • Book dentist appointment

🏷️  DETAILED BREAKDOWN:

   📌 Book dentist appointment
      Category: health
      Priority: medium
      Est. Time: quick
      Context: Personal healthcare appointment scheduling

   📌 Submit quarterly report
      Category: work
      Priority: high
      Est. Time: medium
      Context: Work-related document submission with deadline

============================================================

💾 Results saved to: output/tasks_20251121_143022.json
```

### Example Input Patterns

The AI can understand various input styles:

**Simple list:**
```
Buy groceries, call mom, finish project proposal
```

**Natural language:**
```
I need to schedule a dentist appointment for next week, 
submit my quarterly report by Friday, and pick up dry cleaning
```

**Mixed urgency:**
```
URGENT: Fix production bug, also need to book vacation flights 
and review team's code by tomorrow
```

## 📂 Output Format

The tool generates JSON files in the `output/` directory:
```json
{
  "personal_tasks": [
    "Book dentist appointment"
  ],
  "work_tasks": [
    "Submit quarterly report"
  ],
  "categories": {
    "Book dentist appointment": {
      "category": "health",
      "priority": "medium",
      "estimated_time": "quick",
      "context": "Personal healthcare appointment scheduling"
    },
    "Submit quarterly report": {
      "category": "work",
      "priority": "high",
      "estimated_time": "medium",
      "context": "Work-related document submission"
    }
  },
  "total_tasks": 2,
  "summary": "Two tasks: one health appointment and one work submission",
  "metadata": {
    "processed_at": "2025-11-21T14:30:22.123456",
    "model_used": "gpt-4o-mini",
    "original_input": "Book dentist appointment and submit quarterly report"
  }
}
```

## 🎓 Skills Demonstrated

### AI/ML Integration
- [x] OpenAI API integration
- [x] Prompt engineering for structured output
- [x] JSON response parsing
- [x] Error handling for API calls

### Python Best Practices
- [x] Type hints throughout
- [x] Comprehensive docstrings
- [x] Object-oriented design
- [x] Environment variable management
- [x] Clean code organization

### Software Engineering
- [x] CLI application design
- [x] File I/O operations
- [x] JSON data handling
- [x] Error handling and validation
- [x] User experience considerations

### Professional Development
- [x] API key security (environment variables)
- [x] Virtual environment setup
- [x] Requirements management
- [x] Git best practices (.gitignore)
- [x] Comprehensive documentation

## 💡 Use Cases

This tool is perfect for:

- **Personal Productivity** - Quickly organize daily tasks
- **Project Management** - Extract tasks from meeting notes
- **Email Processing** - Categorize action items from emails
- **Team Coordination** - Structure team assignments
- **Sprint Planning** - Organize development tasks
- **Life Admin** - Separate work from personal obligations

## 🔧 Customization

### Change AI Model

Edit `task_assistant.py` line 73:
```python
model="gpt-4o-mini",  # Change to "gpt-4o" for more powerful analysis
```

### Modify Categories

Edit the prompt in `_create_prompt()` method to add custom categories:
```python
"category": "work|personal|health|finance|learning|custom_category|other",
```

### Adjust Prompt Engineering

The `_create_prompt()` method contains the full GPT prompt. Customize it to:
- Add more metadata fields
- Change categorization logic
- Include additional context
- Modify priority rules

## 📊 API Cost Estimate

Using GPT-4o-mini (as of November 2025):
- **Input:** ~$0.15 per 1M tokens
- **Output:** ~$0.60 per 1M tokens

**Typical usage:**
- Average task input: ~100 tokens
- Average response: ~300 tokens
- **Cost per analysis:** ~$0.0002 (less than a cent!)

Processing 100 task sets ≈ $0.02

## 🚧 Future Enhancements

- [ ] Add due date parsing and extraction
- [ ] Support batch processing from text files
- [ ] Create web interface with Flask/FastAPI
- [ ] Add task export to popular formats (CSV, Markdown, Notion)
- [ ] Implement task dependencies detection
- [ ] Add recurring task identification
- [ ] Create mobile app version
- [ ] Add voice input support
- [ ] Integrate with calendar APIs
- [ ] Multi-language support

## 📸 Screenshots

### Task Analysis in Action
![AI Task Assistant - Basic Analysis](./screenshots/AI-assistant-task1-screenshot.png)
*Basic task analysis showing work and personal task categorization*

### Multiple Tasks Processing
![AI Task Assistant - Multiple Tasks](./screenshots/AI-assistant-task2-screenshot.png)
*Processing multiple tasks with priority and time estimation*

### Urgency Detection
![AI Task Assistant - Urgency Detection](./screenshots/AI-assistant-task3-screenshot.png)
*AI detecting urgent tasks from natural language cues*

### Complex Task Breakdown
![AI Task Assistant - Complex Tasks](./screenshots/AI-assistant-task4-screenshot.png)
*Handling complex, multi-category task inputs*

### Full Terminal Output
![AI Task Assistant - Full Output](./screenshots/AI-task-assistant-screenshot.png)
*Complete terminal interface with formatted results*

## 🎯 Portfolio Value

This project demonstrates:

1. **AI Integration Skills** - Practical use of LLM APIs in real applications
2. **Prompt Engineering** - Structured prompt design for consistent output
3. **API Integration** - Professional handling of external APIs
4. **Python Proficiency** - Clean, type-safe, well-documented code
5. **User Experience** - Thoughtful CLI design and error handling
6. **Security Awareness** - Proper API key management
7. **Production Readiness** - Error handling, logging, and edge cases

## 🤝 Use in Client Projects

This codebase can be easily adapted for:

- Task management systems
- Email processing tools
- Meeting note analyzers
- Project planning assistants
- Productivity applications
- Automation workflows

The modular design makes it simple to:
- Integrate into existing applications
- Customize for specific use cases
- Extend with additional features
- Deploy as a microservice

## 📄 Requirements

See `requirements.txt`:
```
openai==1.54.0
python-dotenv==1.0.0
```

## 🔒 Security Notes

- **Never commit `.env` files** - They contain sensitive API keys
- **Use `.env.example`** - For sharing project structure
- **Rotate API keys** - If accidentally exposed
- **Monitor usage** - Check OpenAI dashboard for unexpected charges
- **Set spending limits** - Configure limits in OpenAI account

## 📝 License

This is a portfolio/demonstration project. Feel free to use it as inspiration for your own projects!

## 👨‍💻 Developer

**Built by Raymond** as part of a freelance portfolio.

**Skills Showcased:**
- AI/ML API Integration
- Python Development
- Prompt Engineering
- CLI Application Design
- JSON Data Processing
- Environment Management
- Git Version Control

## 🌟 Why This Project Stands Out

1. **Practical Application** - Solves a real productivity problem
2. **Modern Tech** - Uses latest OpenAI models
3. **Clean Code** - Professional Python practices
4. **Good UX** - Thoughtful user experience
5. **Well Documented** - Comprehensive README and code comments
6. **Production Ready** - Error handling and edge cases covered
7. **Easy to Extend** - Modular design for customization

---

**Note:** This is a demonstration project showcasing AI integration skills for potential clients and employers. The tool is fully functional and demonstrates production-ready code quality.

**Cost Warning:** This tool uses the OpenAI API which has usage costs. While GPT-4o-mini is very affordable (~$0.0002 per analysis), be mindful of your API usage and set spending limits in your OpenAI account.

---

*Last Updated: November 21, 2025*  
*Portfolio Builder: Raymond*  
*AI Assistant: Claude (Anthropic)*