"""
CLI Wrapper for SQL Agent Scripts

This module provides a common interface for all SQL Agent scripts,
making them more interactive and user-friendly.
"""

import sys
import os
from pathlib import Path
from typing import Optional, Dict, Any

class ScriptCLI:
    """Base CLI wrapper for SQL Agent scripts."""
    
    def __init__(self, script_name: str, description: str):
        self.script_name = script_name
        self.description = description
        self.base_dir = Path(__file__).parent.parent
    
    def show_header(self):
        """Display script header."""
        print(f"\n{'='*60}")
        print(f"🚀 {self.script_name}")
        print(f"📝 {self.description}")
        print(f"{'='*60}")
    
    def show_safety_warning(self, is_dangerous: bool = False):
        """Display safety warning if needed."""
        if is_dangerous:
            print(f"\n⚠️  SAFETY WARNING:")
            print(f"   This script demonstrates DANGEROUS patterns!")
            print(f"   It can execute ANY SQL including DELETE, DROP, etc.")
            print(f"   Use only for educational purposes!")
            
            response = input(f"\n🤔 Do you want to continue? (yes/no): ").strip().lower()
            if response not in ['yes', 'y']:
                print("❌ Operation cancelled.")
                return False
        return True
    
    def check_prerequisites(self) -> bool:
        """Check if prerequisites are met."""
        print(f"\n🔍 Checking prerequisites...")
        
        # Check if database exists
        db_path = self.base_dir / "sql_agent_class.db"
        if not db_path.exists():
            print(f"❌ Database not found: {db_path}")
            print(f"💡 Run 'python cli.py reset-db' to create the database")
            return False
        
        # Check if virtual environment is activated
        if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
            print(f"⚠️  Warning: Virtual environment may not be activated")
        
        print(f"✅ Prerequisites check passed")
        return True
    
    def run_script(self, script_path: str, interactive: bool = True) -> bool:
        """Run the actual script."""
        try:
            if interactive:
                print(f"\n🎯 Running {self.script_name}...")
                print(f"📄 Script: {script_path}")
                print(f"{'='*60}")
            
            # Change to the correct directory
            os.chdir(self.base_dir)
            
            # Import and run the script
            script_module = script_path.replace('.py', '').replace('/', '.')
            exec(f"import {script_module}")
            
            return True
            
        except Exception as e:
            print(f"❌ Error running script: {e}")
            return False
    
    def show_completion_message(self):
        """Show completion message."""
        print(f"\n✅ {self.script_name} completed successfully!")
        print(f"💡 Use 'python cli.py help' to see other available commands")

def create_script_cli(script_name: str, description: str, is_dangerous: bool = False):
    """Factory function to create a script CLI wrapper."""
    
    def wrapper():
        cli = ScriptCLI(script_name, description)
        cli.show_header()
        
        if is_dangerous:
            if not cli.show_safety_warning(is_dangerous=True):
                return
        
        if not cli.check_prerequisites():
            return
        
        # Get the script path
        script_path = f"scripts/{script_name.lower().replace(' ', '_')}.py"
        
        cli.run_script(script_path)
        cli.show_completion_message()
    
    return wrapper
