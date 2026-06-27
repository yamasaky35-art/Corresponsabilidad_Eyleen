"""
URL configuration for intersoft project.
"""

from django.contrib import admin
from django.urls import path

from intersoft_app.views import (
    login_view,
    insertar_centro,
    listar_centro,
    actualizar_centro,
    eliminar_centro,
    logout_view,
    menu,
    
)

urlpatterns = [
    # Administrador
    path('admin/', admin.site.urls),
    


    # Login
    path('', login_view, name='login'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('menu/', menu, name='menu'),

    # CRUD Centro
    path('centro/listar/', listar_centro, name='listar_centro'),
    path('centro/insertar/', insertar_centro, name='insertar_centro'),
    path('centro/actualizar/<int:nit>/', actualizar_centro, name='actualizar_centro'),
    path('centro/eliminar/<int:nit>/', eliminar_centro, name='eliminar_centro'),
]