from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TodoViewSet, async_log_view
from .views_educational import TodoManualView, TodoMixinView, TodoGenericView

# Routers automatically determine the URL structure for ViewSets
router = DefaultRouter()
router.register(r'todos', TodoViewSet, basename='todo')

urlpatterns = [
    # 1. ViewSet URL (Automatic routing)
    path('', include(router.urls)),

    # 2. Async View
    path('async-log/', async_log_view, name='async-log'),

    # 3. Educational Examples (Manual wiring)
    path('manual-todos/', TodoManualView.as_view(), name='manual-todos'),
    path('mixin-todos/', TodoMixinView.as_view(), name='mixin-todos'),
    path('generic-todos/', TodoGenericView.as_view(), name='generic-todos'),
]
