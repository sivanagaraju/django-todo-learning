import logging
from .models import Todo

logger = logging.getLogger(__name__)

class TodoService:
    """
    Service Layer: Encapsulates business logic for Todos.
    
    This demonstrates the pattern of decoupling logic from Views (Controllers).
    Instead of putting logic directly in the view, we call this service.
    This facilitates Dependency Injection and testing.
    """
    
    def create_todo(self, data):
        """
        Creates a new Todo item.
        
        Args:
            data (dict): The data to create the todo with.
            
        Returns:
            Todo: The created todo instance.
        """
        logger.info(f"Service: Creating todo with title: {data.get('title')}")
        # Here you could add extra business logic (e.g., sending emails, validating external rules)
        todo = Todo.objects.create(**data)
        return todo

    def get_all_todos(self):
        return Todo.objects.all()
