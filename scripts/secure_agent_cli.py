#!/usr/bin/env python3
"""
CLI for Secure SQL Agent Demo

This script provides a command-line interface for the secure SQL agent demo.
"""

import sys
import os
from pathlib import Path

# Add the parent directory to the path so we can import the script
sys.path.append(str(Path(__file__).parent.parent))

def main():
    """Main CLI entry point for secure SQL agent demo."""
    
    print(f"\n{'='*60}")
    print(f"🛡️  Secure SQL Agent Demo")
    print(f"📝 Demonstrates SECURE SQL agent with safety guardrails")
    print(f"{'='*60}")
    
    print(f"\n✅ SECURITY FEATURES:")
    print(f"   • Input validation using regex patterns")
    print(f"   • Whitelist approach - only SELECT statements allowed")
    print(f"   • Automatic LIMIT injection to prevent large result sets")
    print(f"   • SQL injection protection through pattern matching")
    print(f"   • Multiple statement prevention")
    print(f"   • Comprehensive error handling")
    print(f"   • Read-only operations only - no data modification")
    
    print(f"\n🎯 This demo will show:")
    print(f"  • Production-ready secure SQL agent implementation")
    print(f"  • Multiple layers of security validation")
    print(f"  • Safe analytics and reporting capabilities")
    print(f"  • How to maintain functionality while adding security")
    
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
    
    # Ask if user wants to continue
    response = input(f"\n🤔 Ready to run the secure agent demo? (yes/no): ").strip().lower()
    if response not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🎯 Running Secure SQL Agent Demo...")
    print(f"🛡️  This agent is safe and production-ready!")
    print(f"{'='*60}")
    
    try:
        # Import and run the script
        from scripts.guardrailed_agent import main as run_demo
        run_demo()
        
        print(f"\n✅ Secure SQL Agent Demo completed successfully!")
        print(f"💡 Key takeaways:")
        print(f"  • Multiple security layers protect against dangerous operations")
        print(f"  • Input validation prevents SQL injection attacks")
        print(f"  • Automatic LIMIT injection prevents resource exhaustion")
        print(f"  • Read-only operations ensure data safety")
        print(f"  • This pattern is safe for production use")
        
        print(f"\n🚀 Next steps:")
        print(f"   • Try 'python cli.py analytics' for advanced features")
        print(f"   • Study the security implementation in the code")
        print(f"   • Apply these patterns to your own projects")
        
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        print(f"💡 Make sure you have:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed")
        print(f"  • Gemini API key configured")
        print(f"  • Database file exists")

if __name__ == "__main__":
    main()
