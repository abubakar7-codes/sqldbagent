#!/usr/bin/env python3
"""
SQL Agent CLI - Command Line Interface for SQL Agent Scripts

This CLI provides easy access to all SQL Agent educational scripts with
interactive options and help documentation.

Usage:
    python cli.py [command] [options]
    
Commands:
    simple-llm      - Run simple LLM agent demo
    simple-agent    - Run basic SQL agent (unrestricted)
    risky-demo      - Run dangerous SQL agent demo (educational)
    secure-agent    - Run secure SQL agent with guardrails
    analytics       - Run advanced analytics SQL agent
    reset-db        - Reset database to initial state
    help            - Show this help message
"""

import sys
import argparse
import subprocess
from pathlib import Path

class SQLAgentCLI:
    """Main CLI class for SQL Agent operations."""
    
    def __init__(self):
        self.scripts_dir = Path(__file__).parent / "scripts"
        self.available_commands = {
            'simple-llm': {
                'script': '00_simple_llm.py',
                'description': 'Simple LLM agent demo without tools',
                'category': 'Basic Demos'
            },
            'simple-agent': {
                'script': '01_simple_agent.py',
                'description': 'Basic SQL agent (unrestricted - dangerous)',
                'category': 'Basic Demos'
            },
            'risky-demo': {
                'script': '02_risky_delete_demo.py',
                'description': 'Dangerous SQL agent demo (educational only)',
                'category': 'Security Demos'
            },
            'secure-agent': {
                'script': '03_guardrailed_agent.py',
                'description': 'Secure SQL agent with safety guardrails',
                'category': 'Security Demos'
            },
            'analytics': {
                'script': '04_complex_queries.py',
                'description': 'Advanced analytics SQL agent',
                'category': 'Advanced Demos'
            },
            'reset-db': {
                'script': 'reset_db.py',
                'description': 'Reset database to initial state',
                'category': 'Utilities'
            }
        }
    
    def show_banner(self):
        """Display the CLI banner."""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                    🛡️  SQL Agent CLI                        ║
║                                                              ║
║  Educational SQL Agent Demonstrations with Gemini AI        ║
║  Progressive Security Learning from Basic to Advanced       ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def show_help(self):
        """Display comprehensive help information."""
        self.show_banner()
        
        print("📚 Available Commands:")
        print("=" * 60)
        
        # Group commands by category
        categories = {}
        for cmd, info in self.available_commands.items():
            category = info['category']
            if category not in categories:
                categories[category] = []
            categories[category].append((cmd, info))
        
        for category, commands in categories.items():
            print(f"\n🔹 {category}:")
            for cmd, info in commands:
                print(f"  {cmd:<15} - {info['description']}")
        
        print(f"\n💡 Usage Examples:")
        print(f"  python cli.py simple-llm")
        print(f"  python cli.py secure-agent")
        print(f"  python cli.py analytics")
        print(f"  python cli.py reset-db")
        
        print(f"\n⚠️  Safety Notes:")
        print(f"  • 'simple-agent' and 'risky-demo' are for educational purposes only")
        print(f"  • 'secure-agent' and 'analytics' are safe for production use")
        print(f"  • Always use 'reset-db' if you want to start fresh")
        
        print(f"\n🔧 Prerequisites:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed (pip install -r requirements.txt)")
        print(f"  • Gemini API key configured")
    
    def list_commands(self):
        """List all available commands."""
        print("📋 Available Commands:")
        print("=" * 40)
        
        for cmd, info in self.available_commands.items():
            print(f"  {cmd:<15} - {info['description']}")
    
    def run_script(self, command, args=None):
        """Run a specific script using CLI wrapper."""
        if command not in self.available_commands:
            print(f"❌ Unknown command: {command}")
            print("Use 'python cli.py help' to see available commands")
            return False
        
        script_info = self.available_commands[command]
        
        # Map commands to CLI wrapper scripts
        cli_wrappers = {
            'simple-llm': 'simple_llm_cli.py',
            'simple-agent': 'simple_agent_cli.py',
            'risky-demo': 'risky_demo_cli.py',
            'secure-agent': 'secure_agent_cli.py',
            'analytics': 'analytics_cli.py',
            'reset-db': 'reset_db_cli.py'
        }
        
        if command in cli_wrappers:
            # Use CLI wrapper
            cli_script = cli_wrappers[command]
            script_path = self.scripts_dir / cli_script
        else:
            # Use original script
            script_path = self.scripts_dir / script_info['script']
        
        if not script_path.exists():
            print(f"❌ Script not found: {script_path}")
            return False
        
        try:
            # Run the script
            result = subprocess.run([sys.executable, str(script_path)] + (args or []), 
                                  cwd=self.scripts_dir.parent)
            return result.returncode == 0
        except Exception as e:
            print(f"❌ Error running script: {e}")
            return False
    
    def interactive_mode(self):
        """Run in interactive mode."""
        self.show_banner()
        print("🎯 Interactive Mode - Choose a command to run:")
        print("=" * 50)
        
        while True:
            print("\n📋 Available Commands:")
            for i, (cmd, info) in enumerate(self.available_commands.items(), 1):
                print(f"  {i}. {cmd:<15} - {info['description']}")
            
            print(f"\n  h. help")
            print(f"  q. quit")
            
            try:
                choice = input("\n🔹 Enter your choice (number or command): ").strip().lower()
                
                if choice in ['q', 'quit', 'exit']:
                    print("👋 Goodbye!")
                    break
                elif choice in ['h', 'help']:
                    self.show_help()
                    continue
                elif choice.isdigit():
                    # Numeric choice
                    choice_num = int(choice)
                    if 1 <= choice_num <= len(self.available_commands):
                        cmd = list(self.available_commands.keys())[choice_num - 1]
                        self.run_script(cmd)
                    else:
                        print("❌ Invalid choice number")
                elif choice in self.available_commands:
                    # Direct command name
                    self.run_script(choice)
                else:
                    print("❌ Invalid choice. Please try again.")
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="SQL Agent CLI - Educational SQL Agent Demonstrations",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py simple-llm      # Run simple LLM demo
  python cli.py secure-agent    # Run secure SQL agent
  python cli.py analytics       # Run analytics agent
  python cli.py reset-db        # Reset database
  python cli.py --interactive   # Interactive mode
  python cli.py --help          # Show help
        """
    )
    
    parser.add_argument('command', nargs='?', help='Command to run')
    parser.add_argument('--interactive', '-i', action='store_true', 
                       help='Run in interactive mode')
    parser.add_argument('--list', '-l', action='store_true',
                       help='List available commands')
    parser.add_argument('--help-commands', action='store_true',
                       help='Show detailed help for all commands')
    
    args = parser.parse_args()
    
    cli = SQLAgentCLI()
    
    if args.help_commands or (args.command and args.command == 'help'):
        cli.show_help()
    elif args.list:
        cli.list_commands()
    elif args.interactive:
        cli.interactive_mode()
    elif args.command:
        cli.run_script(args.command)
    else:
        # No command specified, show help
        cli.show_help()

if __name__ == "__main__":
    main()
