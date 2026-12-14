"""
URL configuration for rutaSurAPI project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from ApptallerRuta import views

router = DefaultRouter()
router.register('Usuarios', views.UsuarioViewSet, basename='usuario')
router.register('categorias', views.CategoriaServicioViewSet, basename='categoria')
router.register('vehiculos', views.VehiculoViewSet, basename='vehiculo')
router.register('ordenes', views.OrdenTrabajoViewSet, basename='orden')

urlpatterns = [
    path('admin/', admin.site.urlpatterns if False else admin.site.urls),
    path('api/', include(router.urls)),
]