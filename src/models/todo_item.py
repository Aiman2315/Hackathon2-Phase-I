"""
Data model for the Todo item.

This module defines the TodoItem class which represents a single task
with properties including ID, title, description, and completion status.
"""

from typing import Optional


class TodoItem:
    """
    Represents a single todo item with properties including ID, title, 
    description, and completion status.
    """
    
    def __init__(self, id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a TodoItem instance.
        
        Args:
            id (int): Unique identifier for the todo item
            title (str): Required title of the todo item
            description (str, optional): Optional description of the todo item
            completed (bool): Boolean flag indicating completion status, defaults to False
            
        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        
        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.completed = completed
    
    def __repr__(self):
        """Return string representation of the TodoItem."""
        return f"TodoItem(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
    
    def __str__(self):
        """Return a user-friendly string representation of the TodoItem."""
        status = "x" if self.completed else " "
        desc_part = f" - {self.description}" if self.description else ""
        return f"{self.id}. [{status}] {self.title}{desc_part}"
    
    def to_dict(self) -> dict:
        """Convert the TodoItem to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create a TodoItem instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description"),
            completed=data.get("completed", False)
        )