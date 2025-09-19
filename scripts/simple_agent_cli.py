#!/usr/bin/env python3
"""
CLI for Simple SQL Agent Demo

This script provides a command-line interface for the basic SQL agent demo.
"""

import sys
import os
from pathlib import Path

# Add the parent directory to the path so we can import the script
sys.path.append(str(Path(__file__).parent.parent))

def main():
    """Main CLI entry point for simple SQL agent demo."""
    
    print(f"\n{'='*60}")
    print(f"🚀 Simple SQL Agent Demo")
    print(f"📝 Demonstrates basic SQL agent capabilities (UNRESTRICTED)")
    print(f"{'='*60}")
    
    print(f"\n⚠️  SAFETY WARNING:")
    print(f"   This agent has NO restrictions and can execute ANY SQL!")
    print(f"   Including DELETE, DROP, INSERT, etc.")
    print(f"   Use only for educational purposes!")
    
    print(f"\n🎯 This demo will show:")
    print(f"  • Basic LangChain SQL agent setup")
    print(f"  • Database connection and querying")
    print(f"  • Natural language to SQL conversion")
    print(f"  • Unrestricted SQL execution (dangerous)")
    
    print(f"\n🔍 Checking prerequisites...")
    
    # Check if database exists
    db_path = Path(__file__).parent.parent / "sql_agent_class.db"
    if not db_path.exists():
        print(f"❌ Database not found: {db_path}")
        print(f"💡 Run 'python cli.py reset-db' to create the database")
        return
    
    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print(f"⚠️  Warning: Virtual environment may not be activated")
    
    print(f"✅ Prerequisites check passed")
    
    # Safety confirmation
    response = input(f"\n🤔 Do you want to continue with the UNRESTRICTED agent? (yes/no): ").strip().lower()
    if response not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🎯 Running Simple SQL Agent Demo...")
    print(f"{'='*60}")
    
    try:
        # Import and run the script
        from scripts.simple_agent import main as run_demo
        run_demo()
        
        print(f"\n✅ Simple SQL Agent Demo completed successfully!")
        print(f"💡 Key takeaways:")
        print(f"  • LangChain makes it easy to create SQL agents")
        print(f"  • But unrestricted access is dangerous!")
        print(f"  • Next: Learn about security guardrails")
        print(f"  • Try 'python cli.py secure-agent' for safe version")
        
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        print(f"💡 Make sure you have:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed")
        print(f"  • Gemini API key configured")
        print(f"  • Database file exists")

if __name__ == "__main__":
    main()
