from rest_framework import generics
from rest_framework import mixins
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Todo
from .serializers import TodoSerializer

# ==============================================================================
# 1. The "Manual" Way (APIView)
# ==============================================================================
class TodoManualView(APIView):
    """
    Lowest level view in DRF.
    You define the standard HTTP methods (get, post, put, delete).
    Good for when you need complete control and don't map directly to a model CRUD.
    """
    def get(self, request):
        todos = Todo.objects.all()
        # manual serialization
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ==============================================================================
# 2. The "Mixin" Way (GenericAPIView + Mixins)
# ==============================================================================
class TodoMixinView(mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    generics.GenericAPIView):
    """
    Using Mixins to build a view.
    GenericAPIView provides the core functionality (queryset, serializer_class).
    Mixins provide the `.list()` and `.create()` actions.
    """
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

# ==============================================================================
# 3. The "Concrete Generic" Way
# ==============================================================================
class TodoGenericView(generics.ListCreateAPIView):
    """
    Even shorter. DRF provides pre-built views that combine GenericAPIView and Mixins.
    ListCreateAPIView = ListModelMixin + CreateModelMixin + GenericAPIView.
    """
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer

# ==============================================================================
# 4. The "ViewSet" Way
# ==============================================================================
# (This is implemented in views.py as TodoViewSet)
# ViewSets combine the logic for a set of related views.
# Instead of 'get', 'post', they map to actions like 'list', 'create', 'retrieve'.
