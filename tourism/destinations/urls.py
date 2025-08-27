from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DestinationViewSet, DestinationImageViewSet
from django.contrib.auth import views as auth_views

from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .views import DestinationViewSet, DestinationImageViewSet

router = DefaultRouter()
router.register(r'destinations', DestinationViewSet)
router.register(r'images', DestinationImageViewSet)


urlpatterns = [

    path('home/', views.destination_list, name='destination_list'),
    path('destination/<int:pk>/', views.destination_detail, name='destination_detail'),
    path('destination/create/', views.destination_create, name='destination_create'),
    path('destination/<int:pk>/update/', views.destination_update, name='destination_update'),
    path('destination/<int:pk>/delete/', views.destination_delete, name='destination_delete'),
    path('destination/add-image/', views.add_image, name='add_image'),
    path('', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),


    path('api/', include(router.urls)),
]