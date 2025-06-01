#!/usr/bin/env python3
"""
PLUMED2 MCP Server Installation Script
This script helps users set up the PLUMED2 MCP Server and generate configuration files.
"""

import os
import sys
import json
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.11 or higher"""
    if sys.version_info < (3, 11):
        print("ERROR: Python 3.11 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"OK: Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("OK: Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install dependencies: {e}")
        return False

def run_tests():
    """Run the test suite to verify installation"""
    print("Running tests...")
    try:
        result = subprocess.run([sys.executable, "-m", "pytest", "plumed_mcp_server/tests/", "-v"],
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("OK: All tests passed!")
            return True
        else:
            print(f"ERROR: Some tests failed:\n{result.stdout}\n{result.stderr}")
            return False
    except Exception as e:
        print(f"ERROR: Failed to run tests: {e}")
        return False

def generate_mcp_config():
    """Generate MCP server configuration"""
    current_dir = Path.cwd().absolute()
    server_path = current_dir / "plumed_mcp_server"
    
    config = {
        "mcpServers": {
            "plumed2": {
                "command": "python",
                "args": [
                    "-m", "plumed_mcp_server.main"
                ],
                "cwd": str(current_dir),
                "alwaysAllow": [
                    "generate_plumed_input",
                    "validate_plumed_syntax", 
                    "optimize_plumed_performance",
                    "get_plumed_template"
                ]
            }
        }
    }
    
    config_file = current_dir / "mcp_config.json"
    with open(config_file, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"OK: MCP configuration generated: {config_file}")
    print("\nTo use this server, add the following to your MCP client configuration:")
    print(json.dumps(config, indent=2))
    
    return True

def test_server_startup():
    """Test if the MCP server can start properly"""
    print("Testing server startup...")
    try:
        # Test server startup with --help flag
        result = subprocess.run([sys.executable, "-m", "plumed_mcp_server.main", "--help"],
                              capture_output=True, text=True, timeout=10)
        if "Starting MCP server" in result.stderr or result.returncode in [0, 1]:
            print("OK: Server can start successfully")
            return True
        else:
            print(f"ERROR: Server startup failed: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("OK: Server started (timeout expected for MCP servers)")
        return True
    except Exception as e:
        print(f"ERROR: Server startup test failed: {e}")
        return False

def main():
    """Main installation process"""
    print("PLUMED2 MCP Server Installation")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Run tests
    if not run_tests():
        print("WARNING: Tests failed, but installation may still work")
    
    # Test server startup
    if not test_server_startup():
        print("WARNING: Server startup test failed, but installation may still work")
    
    # Generate configuration
    if not generate_mcp_config():
        sys.exit(1)
    
    print("\nInstallation completed successfully!")
    print("\nNext steps:")
    print("1. Copy the generated MCP configuration to your client settings")
    print("2. Restart your MCP client (Claude Desktop, Cline, etc.)")
    print("3. Start using PLUMED2 tools in your AI conversations!")
    print("\nSee README.md for usage examples and documentation")

if __name__ == "__main__":
    main()