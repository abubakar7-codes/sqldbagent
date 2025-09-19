#!/usr/bin/env python3
"""
CLI for Database Reset Utility

This script provides a command-line interface for resetting the database.
"""

import sys
import os
from pathlib import Path

# Add the parent directory to the path so we can import the script
sys.path.append(str(Path(__file__).parent.parent))

def main():
    """Main CLI entry point for database reset utility."""
    
    print(f"\n{'='*60}")
    print(f"🔄 Database Reset Utility")
    print(f"📝 Resets the database to initial state with fresh data")
    print(f"{'='*60}")
    
    print(f"\n🎯 This utility will:")
    print(f"  • Drop all existing tables")
    print(f"  • Recreate the database schema")
    print(f"  • Insert fresh sample data")
    print(f"  • Restore the database to initial state")
    
    print(f"\n📊 Database will contain:")
    print(f"  • 6 customers across different regions")
    print(f"  • 6 products in various categories")
    print(f"  • 12 orders with different statuses")
    print(f"  • 12 payments with various methods")
    print(f"  • 2 refunds with reasons")
    print(f"  • 17 order items linking orders to products")
    
    print(f"\n🔍 Checking prerequisites...")
    
    # Check if seed file exists
    seed_path = Path(__file__).parent.parent / "sql_agent_seed.sql"
    if not seed_path.exists():
        print(f"❌ Seed file not found: {seed_path}")
        print(f"💡 Make sure sql_agent_seed.sql exists in the project root")
        return
    
    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print(f"⚠️  Warning: Virtual environment may not be activated")
    
    print(f"✅ Prerequisites check passed")
    
    # Check if database exists
    db_path = Path(__file__).parent.parent / "sql_agent_class.db"
    if db_path.exists():
        print(f"\n⚠️  Existing database found: {db_path}")
        print(f"   This will be completely replaced with fresh data!")
        
        response = input(f"\n🤔 Are you sure you want to reset the database? (yes/no): ").strip().lower()
        if response not in ['yes', 'y']:
            print("❌ Database reset cancelled.")
            return
    else:
        print(f"\n📝 No existing database found. Creating new database...")
    
    print(f"\n🔄 Resetting database...")
    print(f"{'='*60}")
    
    try:
        # Import and run the script
        from scripts.reset_db import main as run_reset
        run_reset()
        
        print(f"\n✅ Database reset completed successfully!")
        print(f"💡 Database is now ready for use with:")
        print(f"  • Fresh sample data")
        print(f"  • All tables properly created")
        print(f"  • Foreign key constraints enabled")
        print(f"  • Ready for SQL agent demonstrations")
        
        print(f"\n🚀 Next steps:")
        print(f"   • Try 'python cli.py simple-llm' for basic demo")
        print(f"   • Try 'python cli.py secure-agent' for safe SQL agent")
        print(f"   • Try 'python cli.py analytics' for advanced features")
        
    except Exception as e:
        print(f"❌ Error resetting database: {e}")
        print(f"💡 Make sure you have:")
        print(f"  • Virtual environment activated")
        print(f"  • Dependencies installed")
        print(f"  • sql_agent_seed.sql file exists")
        print(f"  • Write permissions in the project directory")

if __name__ == "__main__":
    main()
