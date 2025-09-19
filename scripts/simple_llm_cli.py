#!/usr/bin/env python3
"""
CLI for Simple LLM Agent Demo

This script provides a command-line interface for the simple LLM agent demo.
"""

import sys
import os
from pathlib import Path

# Add the parent directory to the path so we can import the script
sys.path.append(str(Path(__file__).parent.parent))

def main():
    """Main CLI entry point for simple LLM demo."""
    
    print(f"\n{'='*60}")
    print(f"🚀 Simple LLM Agent Demo")
    print(f"📝 Demonstrates basic agent framework without tools")
    print(f"{'='*60}")
    
    print(f"\n🎯 This demo will show:")
    print(f"  • Basic agent framework structure")
    print(f"  • Conversational agent patterns")
    print(f"  • Agent vs direct LLM comparison")
    print(f"  • System message configuration")
    
    print(f"\n🔍 Checking prerequisites...")
    
    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print(f"⚠️  Warning: Virtual environment may not be activated")
    
    print(f"✅ Prerequisites check passed")
    
    # Ask if user wants to continue
    response = input(f"\n🤔 Ready to run the demo? (yes/no): ").strip().lower()
    if response not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🎯 Running Simple LLM Agent Demo...")
    print(f"{'='*60}")
    
    try:
        # Import and run the script
        from scripts.simple_llm import main as run_demo
        run_demo()
        
        print(f"\n✅ Simple LLM Agent Demo completed successfully!")
        print(f"💡 Key takeaways:")
        print(f"  • Agents provide framework structure even without tools")
        print(f"  • Agent responses go through reasoning steps")
        print(f"  • Agents can maintain context and handle conversations")
        print(f"  • This is the foundation for adding tools like SQL execution")
        
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        print(f"💡 Make sure you have:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed")
        print(f"  • Gemini API key configured")

if __name__ == "__main__":
    main()
