#!/usr/bin/env python3
"""
Main entry point for the Console-Based Todo Application.

This application allows users to perform CRUD operations on todo items
through a command-line interface. All data is stored in memory only
and resets when the application exits.
"""

import sys
from cli.cli_interface import CLIInterface


def main():
    """Main function to run the todo application."""
    print("Welcome to the Console-Based Todo Application!")
    print("Type 'help' for available commands or 'exit' to quit.\n")
    
    cli = CLIInterface()
    cli.run()


if __name__ == "__main__":
    main()