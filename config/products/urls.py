from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
from .api import ProductViewSet

urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.product_list, name='product_list'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('add/', views.product_create, name='product_create'),
    path('<int:pk>/edit/', views.product_update, name='product_update'),
    path('<int:pk>/delete/', views.product_delete, name='product_delete'),
]



router = DefaultRouter()
router.register('api/products', ProductViewSet)

urlpatterns += router.urls
