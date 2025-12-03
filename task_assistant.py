"""
AI Task Assistant - Intelligent Task Categorization Tool

A Python CLI tool that uses OpenAI's GPT API to intelligently categorize
and organize tasks from natural language input.

Author: Raymond
Date: November 2025
"""

import os
import json
import sys
from datetime import datetime
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()


class TaskAssistant:
    """
    AI-powered task assistant that categorizes and organizes tasks
    using OpenAI's GPT API.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Task Assistant.
        
        Args:
            api_key: OpenAI API key (optional, will use env var if not provided)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        
        if not self.api_key:
            raise ValueError(
                "OpenAI API key not found. Please set OPENAI_API_KEY "
                "environment variable or pass it to the constructor."
            )
        
        self.client = OpenAI(api_key=self.api_key)
        self.output_dir = "output"
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
    
    def categorize_tasks(self, user_input: str) -> Dict[str, Any]:
        """
        Use GPT to categorize tasks from natural language input.
        
        Args:
            user_input: Raw text containing one or more tasks
            
        Returns:
            Dictionary containing categorized tasks with metadata
        """
        print("\n🤖 Analyzing your tasks with AI...")
        
        # Create the prompt for GPT
        prompt = self._create_prompt(user_input)
        
        try:
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful task management assistant that categorizes tasks intelligently."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            # Extract the response
            result_text = response.choices[0].message.content.strip()
            
            # Parse JSON from response
            result = json.loads(result_text)
            
            # Add metadata
            result["metadata"] = {
                "processed_at": datetime.now().isoformat(),
                "model_used": "gpt-4o-mini",
                "original_input": user_input
            }
            
            return result
            
        except json.JSONDecodeError as e:
            print(f"❌ Error parsing AI response: {e}")
            print(f"Raw response: {result_text}")
            raise
        except Exception as e:
            print(f"❌ Error calling OpenAI API: {e}")
            raise
    
    def _create_prompt(self, user_input: str) -> str:
        """
        Create the prompt for GPT to categorize tasks.
        
        Args:
            user_input: Raw user input text
            
        Returns:
            Formatted prompt string
        """
        return f"""
Analyze the following text and extract all tasks mentioned. 
Categorize each task and provide structured information.

Text: "{user_input}"

Return a JSON object with this exact structure:
{{
    "personal_tasks": ["list of personal tasks"],
    "work_tasks": ["list of work tasks"],
    "categories": {{
        "task_name": {{
            "category": "work|personal|health|finance|learning|other",
            "priority": "high|medium|low",
            "estimated_time": "quick|medium|long",
            "context": "brief explanation of the task"
        }}
    }},
    "total_tasks": number,
    "summary": "brief summary of all tasks"
}}

Be precise and extract ALL tasks mentioned. If a task could be both personal and work, 
use the context to decide. Estimate priority based on urgency indicators.

IMPORTANT: Return ONLY the JSON object, no additional text or markdown.
"""
    
    def save_result(self, result: Dict[str, Any], filename: Optional[str] = None) -> str:
        """
        Save the categorized tasks to a JSON file.
        
        Args:
            result: The categorized tasks dictionary
            filename: Optional custom filename
            
        Returns:
            Path to saved file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tasks_{timestamp}.json"
        
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        return filepath
    
    def display_results(self, result: Dict[str, Any]) -> None:
        """
        Display the categorized tasks in a pretty format.
        
        Args:
            result: The categorized tasks dictionary
        """
        print("\n" + "="*60)
        print("📋 TASK ANALYSIS RESULTS")
        print("="*60)
        
        # Summary
        print(f"\n📊 Summary: {result.get('summary', 'N/A')}")
        print(f"📈 Total Tasks Found: {result.get('total_tasks', 0)}")
        
        # Work Tasks
        work_tasks = result.get('work_tasks', [])
        if work_tasks:
            print(f"\n💼 WORK TASKS ({len(work_tasks)}):")
            for task in work_tasks:
                print(f"   • {task}")
        
        # Personal Tasks
        personal_tasks = result.get('personal_tasks', [])
        if personal_tasks:
            print(f"\n🏠 PERSONAL TASKS ({len(personal_tasks)}):")
            for task in personal_tasks:
                print(f"   • {task}")
        
        # Detailed Categories
        categories = result.get('categories', {})
        if categories:
            print(f"\n🏷️  DETAILED BREAKDOWN:")
            for task_name, details in categories.items():
                print(f"\n   📌 {task_name}")
                print(f"      Category: {details.get('category', 'N/A')}")
                print(f"      Priority: {details.get('priority', 'N/A')}")
                print(f"      Est. Time: {details.get('estimated_time', 'N/A')}")
                print(f"      Context: {details.get('context', 'N/A')}")
        
        print("\n" + "="*60)


def main():
    """Main CLI interface for the Task Assistant."""
    
    print("="*60)
    print("🤖 AI TASK ASSISTANT")
    print("="*60)
    print("Powered by OpenAI GPT-4o-mini")
    print()
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in environment variables.")
        print("Please create a .env file with your OpenAI API key.")
        sys.exit(1)
    
    # Initialize assistant
    try:
        assistant = TaskAssistant()
    except ValueError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    
    # Get user input
    print("Enter your tasks (type 'quit' to exit):")
    print("Example: 'Book dentist appointment and submit quarterly report'")
    print()
    
    while True:
        user_input = input("📝 Your tasks: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if not user_input:
            print("⚠️  Please enter some tasks to analyze.")
            continue
        
        try:
            # Categorize tasks
            result = assistant.categorize_tasks(user_input)
            
            # Display results
            assistant.display_results(result)
            
            # Save to file
            filepath = assistant.save_result(result)
            print(f"\n💾 Results saved to: {filepath}")
            
            # Ask if user wants to continue
            print("\n" + "-"*60)
            continue_choice = input("Analyze more tasks? (y/n): ").strip().lower()
            if continue_choice != 'y':
                print("\n👋 Goodbye!")
                break
            print()
            
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            print("Please try again.")
            continue


if __name__ == "__main__":
    main()