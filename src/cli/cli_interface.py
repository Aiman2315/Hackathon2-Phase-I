"""
Command-line interface for the Todo application.

This module contains the CLIInterface class which handles all user interactions
through the command-line, parses commands, and connects them to the service layer.
"""

import sys
import shlex
from typing import List, Optional
from services.todo_service import TodoService


class CLIInterface:
    """
    Class for handling command-line interface interactions.
    """
    
    def __init__(self):
        """Initialize the CLI interface with a TodoService instance."""
        self.service = TodoService()
        self.running = True
    
    def run(self):
        """
        Main loop for the CLI interface.
        Continuously prompts the user for commands and executes them.
        """
        while self.running:
            try:
                # Display prompt and get user input
                user_input = input("> ").strip()
                
                # Skip empty input
                if not user_input:
                    continue
                
                # Parse the command and arguments
                command_parts = self.parse_command(user_input)
                
                if not command_parts:
                    print("Invalid command format. Type 'help' for available commands.")
                    continue
                
                command = command_parts[0].lower()
                
                # Execute the appropriate command
                if command == "add":
                    self.handle_add(command_parts[1:])
                elif command == "list":
                    self.handle_list(command_parts[1:])
                elif command == "update":
                    self.handle_update(command_parts[1:])
                elif command == "complete":
                    self.handle_complete(command_parts[1:])
                elif command == "delete":
                    self.handle_delete(command_parts[1:])
                elif command == "help":
                    self.handle_help(command_parts[1:])
                elif command == "exit":
                    self.handle_exit(command_parts[1:])
                else:
                    print(f"Unknown command: {command}. Type 'help' for available commands.")
                    
            except KeyboardInterrupt:
                print("\nReceived interrupt signal. Exiting...")
                self.running = False
            except EOFError:
                print("\nEnd of input received. Exiting...")
                self.running = False
            except Exception as e:
                print(f"An error occurred: {e}")
        
        print("Goodbye!")
    
    def parse_command(self, user_input: str) -> List[str]:
        """
        Parse the user input into command and arguments.
        
        Args:
            user_input (str): Raw user input string
            
        Returns:
            List[str]: List with command as first element and arguments as remaining elements
        """
        try:
            # Use shlex to properly handle quoted arguments
            parts = shlex.split(user_input)
            return parts
        except ValueError:
            # If there's an issue with quotes, return empty list
            return []
    
    def handle_add(self, args: List[str]):
        """
        Handle the 'add' command to create a new todo item.
        
        Args:
            args (List[str]): Arguments for the add command [title, optional description]
        """
        if len(args) < 1:
            print("Usage: add \"<title>\" [\"<description>\"]")
            return
        
        title = args[0]
        description = args[1] if len(args) > 1 else None
        
        try:
            new_todo = self.service.add_todo(title, description)
            print(f"Added todo #{new_todo.id}: {new_todo.title}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_list(self, args: List[str]):
        """
        Handle the 'list' command to display all todo items.
        
        Args:
            args (List[str]): Arguments for the list command (none expected)
        """
        if args:
            print("Usage: list")
            return
        
        todos = self.service.get_all_todos()
        
        if not todos:
            print("No todos found.")
        else:
            for todo in todos:
                print(todo)
    
    def handle_update(self, args: List[str]):
        """
        Handle the 'update' command to modify an existing todo item.
        
        Args:
            args (List[str]): Arguments for the update command [id, title, optional description]
        """
        if len(args) < 2:
            print("Usage: update <id> \"<new_title>\" [\"<new_description>\"]")
            return
        
        try:
            todo_id = int(args[0])
        except ValueError:
            print("Error: ID must be an integer")
            return
        
        title = args[1]
        description = args[2] if len(args) > 2 else None
        
        try:
            updated_todo = self.service.update_todo(todo_id, title, description)
            if updated_todo:
                print(f"Updated todo #{updated_todo.id}")
            else:
                print(f"Error: Todo with ID {todo_id} not found")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_complete(self, args: List[str]):
        """
        Handle the 'complete' command to toggle completion status of a todo item.
        
        Args:
            args (List[str]): Arguments for the complete command [id]
        """
        if len(args) != 1:
            print("Usage: complete <id>")
            return
        
        try:
            todo_id = int(args[0])
        except ValueError:
            print("Error: ID must be an integer")
            return
        
        updated_todo = self.service.toggle_completion(todo_id)
        if updated_todo:
            status = "complete" if updated_todo.completed else "incomplete"
            print(f"Marked todo #{updated_todo.id} as {status}")
        else:
            print(f"Error: Todo with ID {todo_id} not found")
    
    def handle_delete(self, args: List[str]):
        """
        Handle the 'delete' command to remove a todo item.
        
        Args:
            args (List[str]): Arguments for the delete command [id]
        """
        if len(args) != 1:
            print("Usage: delete <id>")
            return
        
        try:
            todo_id = int(args[0])
        except ValueError:
            print("Error: ID must be an integer")
            return
        
        if self.service.delete_todo(todo_id):
            print(f"Deleted todo #{todo_id}")
        else:
            print(f"Error: Todo with ID {todo_id} not found")
    
    def handle_help(self, args: List[str]):
        """
        Handle the 'help' command to display available commands.
        
        Args:
            args (List[str]): Arguments for the help command (none expected)
        """
        if args:
            print("Usage: help")
            return
        
        print("\nAvailable commands:")
        print("  add \"<title>\" [\"<description>\"] - Add a new todo")
        print("  list - List all todos")
        print("  update <id> \"<new_title>\" [\"<new_description>\"] - Update a todo")
        print("  complete <id> - Toggle completion status of a todo")
        print("  delete <id> - Delete a todo")
        print("  help - Show this help message")
        print("  exit - Exit the application\n")
    
    def handle_exit(self, args: List[str]):
        """
        Handle the 'exit' command to terminate the application.
        
        Args:
            args (List[str]): Arguments for the exit command (none expected)
        """
        if args:
            print("Usage: exit")
            return
        
        self.running = False