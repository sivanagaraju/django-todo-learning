import asyncio
import logging
from django.http import JsonResponse
from rest_framework import viewsets, permissions
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from .models import Todo
from .serializers import TodoSerializer
from .services import TodoService

logger = logging.getLogger(__name__)

class TodoViewSet(viewsets.ModelViewSet):
    """
    Standard REST API ViewSet.
    
    This provides `list`, `create`, `retrieve`, `update`, `destroy` actions automatically.
    
    Features:
    - Pagination (configured in settings)
    - Filtering (DjangoFilterBackend)
    - Searching (SearchFilter)
    - Ordering (OrderingFilter)
    """
    queryset = Todo.objects.all().order_by('-created_at')
    serializer_class = TodoSerializer
    permission_classes = [permissions.AllowAny] # Allow anyone to CRUD for demo purposes
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['completed']  # ?completed=true
    search_fields = ['title', 'description'] # ?search=keyword
    ordering_fields = ['created_at', 'title'] # ?ordering=title

    def create(self, request, *args, **kwargs):
        """
        Override create to fully use the Service Layer and return the response.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Dependency Injection (Manual)
        service = TodoService()
        instance = service.create_todo(serializer.validated_data)
        
        headers = self.get_success_headers(serializer.data)
        return Response(TodoSerializer(instance).data, status=201, headers=headers)


# NOTE: For Async views in Django, using a standard async def with JsonResponse
# is often cleaner than wrapping it in DRF's @api_view if you encounter dispatch issues.
async def async_log_view(request):
    """
    Demonstrates an Asynchronous API View.
    This is a pure Django async view.
    """
    logger.info("AsyncView: Starting async operation...")
    
    # Simulate a non-blocking I/O operation (e.g., calling another API)
    await asyncio.sleep(1) 
    
    logger.info("AsyncView: Finished async operation.")
    return JsonResponse({"message": "This was an async response!", "status": "success"})
