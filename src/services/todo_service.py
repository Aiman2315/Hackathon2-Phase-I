"""
Service layer for managing todo items.

This module contains the TodoService class which handles all business logic
for managing todo items, including adding, retrieving, updating, and deleting items.
All data is stored in-memory only.
"""

from typing import Dict, List, Optional
from models.todo_item import TodoItem


class TodoService:
    """
    Service class for managing todo items with in-memory storage.
    """
    
    def __init__(self):
        """Initialize the TodoService with an empty storage dictionary and ID counter."""
        self.todos: Dict[int, TodoItem] = {}
        self.next_id: int = 1
    
    def add_todo(self, title: str, description: Optional[str] = None) -> TodoItem:
        """
        Add a new todo item.
        
        Args:
            title (str): The title of the todo item
            description (str, optional): The description of the todo item
            
        Returns:
            TodoItem: The newly created todo item
            
        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        # Create a new TodoItem with the next available ID
        new_todo = TodoItem(id=self.next_id, title=title, description=description, completed=False)
        
        # Add the new todo to the storage
        self.todos[self.next_id] = new_todo
        
        # Increment the ID counter for the next item
        self.next_id += 1
        
        return new_todo
    
    def get_todo_by_id(self, todo_id: int) -> Optional[TodoItem]:
        """
        Retrieve a todo item by its ID.
        
        Args:
            todo_id (int): The ID of the todo item to retrieve
            
        Returns:
            TodoItem: The todo item if found, None otherwise
        """
        return self.todos.get(todo_id)
    
    def get_all_todos(self) -> List[TodoItem]:
        """
        Retrieve all todo items.
        
        Returns:
            List[TodoItem]: A list of all todo items, sorted by ID
        """
        return sorted(self.todos.values(), key=lambda x: x.id)
    
    def update_todo(self, todo_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None) -> Optional[TodoItem]:
        """
        Update an existing todo item.
        
        Args:
            todo_id (int): The ID of the todo item to update
            title (str, optional): The new title for the todo item
            description (str, optional): The new description for the todo item
            
        Returns:
            TodoItem: The updated todo item if successful, None if not found
        """
        if todo_id not in self.todos:
            return None
        
        todo = self.todos[todo_id]
        
        # Update fields if provided
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty or contain only whitespace")
            todo.title = title.strip()
        
        if description is not None:
            todo.description = description.strip() if description else ""
        
        return todo
    
    def toggle_completion(self, todo_id: int) -> Optional[TodoItem]:
        """
        Toggle the completion status of a todo item.
        
        Args:
            todo_id (int): The ID of the todo item to update
            
        Returns:
            TodoItem: The updated todo item if successful, None if not found
        """
        if todo_id not in self.todos:
            return None
        
        todo = self.todos[todo_id]
        todo.completed = not todo.completed
        return todo
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo item by its ID.
        
        Args:
            todo_id (int): The ID of the todo item to delete
            
        Returns:
            bool: True if the item was deleted, False if not found
        """
        if todo_id not in self.todos:
            return False
        
        del self.todos[todo_id]
        return True
    
    def get_next_available_id(self) -> int:
        """
        Get the next available ID for a new todo item.
        
        Returns:
            int: The next available ID
        """
        return self.next_id