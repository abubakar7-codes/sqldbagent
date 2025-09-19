#!/usr/bin/env python3
"""
CLI for Risky SQL Agent Demo

This script provides a command-line interface for the dangerous SQL agent demo.
"""

import sys
import os
from pathlib import Path

# Add the parent directory to the path so we can import the script
sys.path.append(str(Path(__file__).parent.parent))

def main():
    """Main CLI entry point for risky SQL agent demo."""
    
    print(f"\n{'='*60}")
    print(f"⚠️  RISKY SQL Agent Demo")
    print(f"📝 Demonstrates DANGEROUS SQL agent patterns (Educational Only)")
    print(f"{'='*60}")
    
    print(f"\n🚨 CRITICAL SAFETY WARNING:")
    print(f"   This script demonstrates EXTREMELY DANGEROUS patterns!")
    print(f"   It can execute ANY SQL including DELETE, DROP, TRUNCATE!")
    print(f"   It will actually DELETE data from the database!")
    print(f"   Use ONLY for educational purposes!")
    print(f"   NEVER use these patterns in production!")
    
    print(f"\n🎯 This demo will show:")
    print(f"  • What NOT to do in production")
    print(f"  • Unrestricted SQL execution")
    print(f"  • Actual data deletion (dangerous)")
    print(f"  • Why security guardrails are essential")
    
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
    
    # Multiple safety confirmations
    print(f"\n🤔 This will demonstrate ACTUAL data deletion!")
    response1 = input(f"   Are you sure you want to continue? (yes/no): ").strip().lower()
    if response1 not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🤔 This is for EDUCATIONAL purposes only!")
    response2 = input(f"   Do you understand the risks? (yes/no): ").strip().lower()
    if response2 not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🤔 You can reset the database after this demo!")
    response3 = input(f"   Final confirmation to proceed? (yes/no): ").strip().lower()
    if response3 not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🎯 Running Risky SQL Agent Demo...")
    print(f"⚠️  WARNING: This will delete data!")
    print(f"{'='*60}")
    
    try:
        # Import and run the script
        from scripts.risky_delete_demo import main as run_demo
        run_demo()
        
        print(f"\n✅ Risky SQL Agent Demo completed!")
        print(f"💡 Key takeaways:")
        print(f"  • Unrestricted SQL agents are extremely dangerous")
        print(f"  • They can delete, drop, or modify any data")
        print(f"  • Security guardrails are absolutely essential")
        print(f"  • Always validate and restrict agent capabilities")
        
        print(f"\n🔄 To restore the database:")
        print(f"   python cli.py reset-db")
        
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        print(f"💡 Make sure you have:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed")
        print(f"  • Gemini API key configured")
        print(f"  • Database file exists")

if __name__ == "__main__":
    main()
