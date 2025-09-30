from django.urls import path
from . import views

urlpatterns = [
    path('', views.TareaListView.as_view(), name='tarea-list'),
    path('<int:pk>/', views.TareaDetailView.as_view(), name='tarea-detail'),
    path('crear/', views.TareaCreateView.as_view(), name='tarea-create'),
    path('<int:pk>/editar/', views.TareaUpdateView.as_view(), name='tarea-update'),
    path('<int:pk>/eliminar/', views.TareaDeleteView.as_view(), name='tarea-delete'),
]
