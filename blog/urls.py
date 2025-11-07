from django.urls import path
from django.shortcuts import redirect
from blog import views

def home_redirect(request):
    return redirect('login_usuario')

urlpatterns = [
    path('', home_redirect, name='home_redirect'),  # redirige raíz al login
    path('inicio/', views.index, name='index'),
    path('admin_index/', views.index, name='admin_index'),  # usa misma vista, cambia template
    path('crear/', views.crear_post, name='crear_post'),
    path('editar/<int:post_id>/', views.editar_post, name='editar_post'),
    path('eliminar/<int:post_id>/', views.eliminar_post, name='eliminar_post'),
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/<int:user_id>/', views.detalle_usuario, name='detalle_usuario'),
    path('usuarios/<int:user_id>/eliminar/', views.eliminar_usuario, name='eliminar_usuario'),
    path('usuarios/nuevo/', views.crear_usuario, name='crear_usuario'),
    path('about/', views.about_me, name='about_me'),
]



          # El index ahora está en /inicio/

