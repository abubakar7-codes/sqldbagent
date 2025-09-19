#!/usr/bin/env python3
"""
CLI for Advanced Analytics SQL Agent Demo

This script provides a command-line interface for the advanced analytics SQL agent demo.
"""

import sys
import os
from pathlib import Path

# Add the parent directory to the path so we can import the script
sys.path.append(str(Path(__file__).parent.parent))

def main():
    """Main CLI entry point for analytics SQL agent demo."""
    
    print(f"\n{'='*60}")
    print(f"📊 Advanced Analytics SQL Agent Demo")
    print(f"📝 Demonstrates sophisticated business intelligence capabilities")
    print(f"{'='*60}")
    
    print(f"\n🔒 SECURITY FEATURES:")
    print(f"   • Inherits all security guardrails from secure agent")
    print(f"   • Read-only operations only")
    print(f"   • Input validation and SQL injection protection")
    print(f"   • Automatic result set limiting")
    
    print(f"\n📈 ANALYTICS CAPABILITIES:")
    print(f"   • Complex multi-table JOINs for business intelligence")
    print(f"   • Revenue analysis and customer lifetime value calculations")
    print(f"   • Time-series analysis with date functions and aggregations")
    print(f"   • Product performance rankings and trend analysis")
    print(f"   • Multi-turn conversations for iterative data exploration")
    
    print(f"\n🎯 This demo will show:")
    print(f"  • Advanced business intelligence queries")
    print(f"  • Revenue analysis with cross-table aggregations")
    print(f"  • Weekly trend analysis using date functions")
    print(f"  • Customer lifecycle analysis with segmentation")
    print(f"  • Lifetime value rankings with complex calculations")
    print(f"  • Category performance analysis with drill-down capabilities")
    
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
    response = input(f"\n🤔 Ready to run the analytics agent demo? (yes/no): ").strip().lower()
    if response not in ['yes', 'y']:
        print("❌ Demo cancelled.")
        return
    
    print(f"\n🎯 Running Advanced Analytics SQL Agent Demo...")
    print(f"📊 This agent provides sophisticated business intelligence!")
    print(f"{'='*60}")
    
    try:
        # Import and run the script
        from scripts.complex_queries import main as run_demo
        run_demo()
        
        print(f"\n✅ Advanced Analytics SQL Agent Demo completed successfully!")
        print(f"💡 Key takeaways:")
        print(f"  • Advanced analytics can be built on secure foundations")
        print(f"  • Complex business logic can be implemented safely")
        print(f"  • Multi-turn conversations enable iterative analysis")
        print(f"  • Revenue calculations and trend analysis are powerful")
        print(f"  • This pattern is suitable for production analytics systems")
        
        print(f"\n🚀 Next steps:")
        print(f"   • Study the analytics implementation in the code")
        print(f"   • Try different business intelligence queries")
        print(f"   • Apply these patterns to your own analytics projects")
        print(f"   • Consider implementing similar systems for your business")
        
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        print(f"💡 Make sure you have:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed")
        print(f"  • Gemini API key configured")
        print(f"  • Database file exists")

if __name__ == "__main__":
    main()
