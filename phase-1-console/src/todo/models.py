"""Task data model for the todo application."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a single todo item."""

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: Optional[datetime] = None

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or len(self.title) < 1:
            raise ValueError("Task title must be at least 1 character")
        if len(self.title) > 200:
            raise ValueError("Task title must be no more than 200 characters")
        if self.description and len(self.description) > 1000:
            raise ValueError("Task description must be no more than 1000 characters")
        if self.created_at is None:
            self.created_at = datetime.now()