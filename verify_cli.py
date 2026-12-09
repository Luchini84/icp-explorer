#!/usr/bin/env python3
"""
Verify CLI Installation and Structure

This script checks that all CLI components are properly installed
and configured, without making any API calls.
"""

import sys
from pathlib import Path


def check_file_exists(filepath: str, description: str) -> bool:
    """Check if a file exists."""
    path = Path(filepath)
    if path.exists():
        size = path.stat().st_size
        print(f"✅ {description:40s} ({size:,} bytes)")
        return True
    else:
        print(f"❌ {description:40s} MISSING")
        return False


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    if version >= (3, 8):
        print(f"✅ Python Version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python Version: {version.major}.{version.minor}.{version.micro} (need 3.8+)")
        return False


def check_dependencies():
    """Check if required dependencies are installed."""
    deps = {
        'click': 'CLI framework',
        'httpx': 'HTTP client',
        'dotenv': 'Environment loader (optional)'
    }
    
    results = []
    for module, description in deps.items():
        try:
            if module == 'dotenv':
                __import__('dotenv')
            else:
                __import__(module)
            print(f"✅ {description:40s}")
            results.append(True)
        except ImportError:
            if module == 'dotenv':
                print(f"⚠️  {description:40s} (optional, recommended)")
                results.append(True)  # Optional
            else:
                print(f"❌ {description:40s}")
                results.append(False)
    
    return all(results)


def check_cli_structure():
    """Check CLI file structure."""
    print("\n" + "=" * 80)
    print("CHECKING CLI STRUCTURE")
    print("=" * 80 + "\n")
    
    files = {
        "experiments_cli.py": "Main CLI tool",
        "requirements-cli.txt": "Dependencies file",
        "setup.py": "Package setup file",
        "README-CLI.md": "Main documentation",
        "QUICKSTART-CLI.md": "Quick start guide",
        "CLI-EXTRACTION-SUMMARY.md": "Extraction summary",
    }
    
    results = []
    for filepath, description in files.items():
        results.append(check_file_exists(filepath, description))
    
    # Check examples directory
    print()
    examples_dir = Path("examples")
    if examples_dir.exists():
        print("✅ Examples directory exists")
        for example_file in examples_dir.glob("*"):
            if example_file.is_file():
                print(f"   - {example_file.name}")
        results.append(True)
    else:
        print("❌ Examples directory missing")
        results.append(False)
    
    return all(results)


def check_cli_commands():
    """Check if CLI commands work."""
    print("\n" + "=" * 80)
    print("CHECKING CLI COMMANDS")
    print("=" * 80 + "\n")
    
    try:
        import experiments_cli
        print("✅ experiments_cli module imports successfully")
        
        # Check if main CLI object exists
        if hasattr(experiments_cli, 'cli'):
            print("✅ CLI command group found")
            
            # List available commands
            cli_commands = [
                'analyze',
                'inject',
                'batch-analyze',
                'list-engines',
                'setup-env'
            ]
            
            print("\n📋 Available Commands:")
            for cmd in cli_commands:
                print(f"   - {cmd}")
            
            return True
        else:
            print("❌ CLI command group not found")
            return False
    except Exception as e:
        print(f"❌ Failed to import experiments_cli: {e}")
        return False


def check_environment():
    """Check environment configuration."""
    print("\n" + "=" * 80)
    print("CHECKING ENVIRONMENT")
    print("=" * 80 + "\n")
    
    env_file = Path(".env")
    template_file = Path(".env.template")
    
    if env_file.exists():
        print("✅ .env file exists")
        # Don't read API keys for security
        print("   (API keys not verified for security)")
        return True
    elif template_file.exists():
        print("⚠️  .env.template exists but .env not found")
        print("   Run: cp .env.template .env")
        print("   Then add your API keys")
        return False
    else:
        print("ℹ️  No environment files found yet")
        print("   Run: python experiments_cli.py setup-env")
        return False


def main():
    """Run all checks."""
    print("=" * 80)
    print("ICP EXPLORER CLI - INSTALLATION VERIFICATION")
    print("=" * 80 + "\n")
    
    checks = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "CLI Structure": check_cli_structure(),
        "CLI Commands": check_cli_commands(),
        "Environment": check_environment()
    }
    
    print("\n" + "=" * 80)
    print("VERIFICATION SUMMARY")
    print("=" * 80 + "\n")
    
    all_passed = True
    for check_name, result in checks.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check_name:30s}: {status}")
        if not result:
            all_passed = False
    
    print("\n" + "=" * 80)
    
    if all_passed:
        print("✅ ALL CHECKS PASSED!")
        print("\nYou're ready to use the CLI!")
        print("\nNext steps:")
        print("  1. Configure API keys: cp .env.template .env")
        print("  2. List engines: python experiments_cli.py list-engines")
        print("  3. Run first test: python experiments_cli.py analyze test.html")
        print("  4. Read documentation: cat README-CLI.md")
        return 0
    else:
        print("❌ SOME CHECKS FAILED")
        print("\nFix the issues above and run this script again.")
        print("\nFor help:")
        print("  - Install dependencies: pip install -r requirements-cli.txt")
        print("  - Read QUICKSTART-CLI.md for setup guide")
        return 1


if __name__ == '__main__':
    sys.exit(main())

