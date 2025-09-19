# 🛡️ SQL Agent CLI - Command Line Interface

A comprehensive command-line interface for the SQL Agent educational project, providing easy access to all demonstrations and utilities.

## 🚀 Quick Start

```bash
# Show help and available commands
python cli.py help

# Run in interactive mode
python cli.py --interactive

# Run specific commands
python cli.py simple-llm
python cli.py secure-agent
python cli.py analytics
python cli.py reset-db
```

## 📋 Available Commands

### 🔹 Basic Demos
- **`simple-llm`** - Simple LLM agent demo without tools
- **`simple-agent`** - Basic SQL agent (unrestricted - dangerous)

### 🔹 Security Demos
- **`risky-demo`** - Dangerous SQL agent demo (educational only)
- **`secure-agent`** - Secure SQL agent with safety guardrails

### 🔹 Advanced Demos
- **`analytics`** - Advanced analytics SQL agent

### 🔹 Utilities
- **`reset-db`** - Reset database to initial state

## 🎯 Command Details

### `simple-llm`
**Purpose**: Demonstrates basic agent framework without tools
**Safety Level**: ✅ Safe
**Use Case**: Learning agent structure and conversation patterns

**Features**:
- Agent framework with zero tools
- Conversational agent patterns
- Agent vs direct LLM comparison
- System message configuration

### `simple-agent`
**Purpose**: Basic SQL agent with unrestricted access
**Safety Level**: ⚠️ Dangerous (educational only)
**Use Case**: Understanding basic SQL agent capabilities

**Features**:
- LangChain SQL agent setup
- Database connection and querying
- Natural language to SQL conversion
- **WARNING**: Can execute ANY SQL including DELETE, DROP, etc.

### `risky-demo`
**Purpose**: Demonstrates dangerous SQL agent patterns
**Safety Level**: 🚨 Extremely Dangerous
**Use Case**: Educational - shows what NOT to do

**Features**:
- Unrestricted SQL execution
- Actual data deletion (dangerous)
- Why security guardrails are essential
- **WARNING**: Will actually delete data from database!

### `secure-agent`
**Purpose**: Production-ready secure SQL agent
**Safety Level**: ✅ High Security
**Use Case**: Safe analytics and reporting

**Security Features**:
- Input validation using regex patterns
- Whitelist approach - only SELECT statements allowed
- Automatic LIMIT injection to prevent large result sets
- SQL injection protection through pattern matching
- Multiple statement prevention
- Comprehensive error handling
- Read-only operations only

### `analytics`
**Purpose**: Advanced business intelligence and analytics
**Safety Level**: ✅ High Security (inherits all guardrails)
**Use Case**: Production analytics and reporting systems

**Advanced Features**:
- Complex multi-table JOINs for business intelligence
- Revenue analysis and customer lifetime value calculations
- Time-series analysis with date functions and aggregations
- Product performance rankings and trend analysis
- Multi-turn conversations for iterative data exploration

### `reset-db`
**Purpose**: Reset database to initial state
**Safety Level**: ✅ Safe
**Use Case**: Restore database after dangerous demos

**Features**:
- Drops all existing tables
- Recreates database schema
- Inserts fresh sample data
- Restores database to initial state

## 🎮 Interactive Mode

Run the CLI in interactive mode for a guided experience:

```bash
python cli.py --interactive
```

Interactive mode provides:
- Numbered menu of available commands
- Detailed descriptions for each option
- Safety warnings for dangerous operations
- Easy navigation and selection

## 🔧 Prerequisites

Before using the CLI, ensure you have:

1. **Virtual Environment Activated**
   ```bash
   source .venv/bin/activate  # Linux/Mac
   .venv\Scripts\activate     # Windows
   ```

2. **Dependencies Installed**
   ```bash
   pip install -r requirements.txt
   ```

3. **Gemini API Key Configured**
   - The API key is already integrated in the scripts
   - Key: `AIzaSyASQpVaGCTRdxoex8SGh2BHCSQxSYi6eSE`

4. **Database File**
   - Run `python cli.py reset-db` to create the database
   - Or ensure `sql_agent_class.db` exists

## ⚠️ Safety Guidelines

### Development Environment
- ✅ Use the provided SQLite database for learning
- ✅ Test all security features thoroughly
- ✅ Understand each validation layer before proceeding

### Production Considerations
- ❌ **NEVER** use the dangerous patterns from `risky-demo` in production
- ✅ Always use read-only database users for analytics agents
- ✅ Implement comprehensive logging and monitoring
- ✅ Regular security audits and testing
- ✅ Schema-based access controls and table restrictions

### Risk Mitigation
- **Database isolation**: Use dedicated analytics databases
- **User permissions**: Implement least-privilege access
- **Monitoring**: Log all agent queries and results
- **Rate limiting**: Prevent resource exhaustion attacks
- **Regular audits**: Review agent behavior and query patterns

## 🎓 Learning Path

### Recommended Order
1. **Start with `simple-llm`** - Understand basic agent concepts
2. **Run `simple-agent`** - See how easy it is to create an unrestricted agent
3. **Study `risky-demo`** (carefully!) - Understand security vulnerabilities
4. **Explore `secure-agent`** - Learn comprehensive security implementation
5. **Try `analytics`** - Discover advanced analytics capabilities

### Key Learning Objectives
- **Security mindset**: Always validate and restrict agent capabilities
- **Progressive enhancement**: Build security incrementally
- **Error handling**: Provide helpful feedback without exposing vulnerabilities
- **Performance consideration**: Limit result sets and prevent resource exhaustion
- **Business context**: Understand the domain for better analytics

## 🔍 Troubleshooting

### Common Issues

**"ModuleNotFoundError" for LangChain packages**
```bash
# Ensure virtual environment is activated and dependencies installed
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

**"Database file not found"**
```bash
# Reset the database
python cli.py reset-db
```

**"Gemini API key not found"**
- The API key is already integrated in the scripts
- Check your internet connection for API calls

**Pydantic validation errors**
- Ensure you're using Python 3.8+ with compatible package versions
- Check that type annotations are properly formatted

### Getting Help
- Check the comprehensive inline documentation in each script
- Review error messages carefully - they provide specific guidance
- Test with simple queries first before attempting complex analytics
- Use the interactive mode for guided experience

## 📁 File Structure

```
SQLAgent/
├── cli.py                    # Main CLI entry point
├── CLI_README.md            # This documentation
├── scripts/
│   ├── 00_simple_llm.py     # Original simple LLM script
│   ├── 01_simple_agent.py   # Original simple agent script
│   ├── 02_risky_delete_demo.py # Original risky demo script
│   ├── 03_guardrailed_agent.py # Original secure agent script
│   ├── 04_complex_queries.py # Original analytics script
│   ├── reset_db.py          # Original reset script
│   ├── simple_llm_cli.py    # CLI wrapper for simple LLM
│   ├── simple_agent_cli.py  # CLI wrapper for simple agent
│   ├── risky_demo_cli.py    # CLI wrapper for risky demo
│   ├── secure_agent_cli.py  # CLI wrapper for secure agent
│   ├── analytics_cli.py     # CLI wrapper for analytics
│   └── reset_db_cli.py      # CLI wrapper for reset utility
└── sql_agent_class.db       # SQLite database
```

## 🤝 Contributing

This is an educational repository. Contributions that enhance the learning experience are welcome:

- **Documentation improvements**: Clearer explanations or additional examples
- **Security enhancements**: Additional validation patterns or safety measures
- **Analytics examples**: More sophisticated business intelligence queries
- **Error handling**: Better user experience and debugging information

## 📄 License

Educational use encouraged. Please reference this repository when using the patterns in your own projects.

---

**🎯 Remember**: The goal is to understand the progression from dangerous to secure SQL agent implementations. Start with the basics, understand the risks, then build robust, production-ready solutions.
