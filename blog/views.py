# from django.shortcuts import render, redirect
# from blog.models import Post
# from accounts.models import Usuario

# def index(request):
#     usuario_id = request.session.get('usuario_id')
#     if not usuario_id:
#         return redirect('login_usuario')

#     usuario = Usuario.objects.get(id=usuario_id)

#     consulta = request.GET.get('consulta', '')
#     if consulta:
#         posts = Post.objects.filter(titulo__icontains=consulta) | Post.objects.filter(categoria__nombre__icontains=consulta)
#     else:
#         posts = Post.objects.all().order_by('-fecha_creacion')

#     # Aquí defines cómo saber si el usuario es admin
#     # Puedes usar usuario.email == 'admin@tudominio.com' o un campo is_admin en tu modelo
#     if usuario.email == 'admin@tudominio.com':  
#         return render(request, 'blog/admin_index.html', {'posts': posts, 'consulta': consulta, 'usuario': usuario})

#     return render(request, 'blog/index.html', {'posts': posts, 'consulta': consulta, 'usuario': usuario})

# from django.shortcuts import render, redirect
# from accounts.models import Usuario
# from blog.models import Post

# def index(request):
#     # si no hay sesión activa, mandamos al login
#     if not request.session.get('usuario_id'):
#         return redirect('login_usuario')

#     usuario_id = request.session.get('usuario_id')
#     usuario = Usuario.objects.get(id=usuario_id)

#     # si es admin, mostramos vista de admin
#     if usuario.es_admin:
#         posts = Post.objects.all()
#         return render(request, 'blog/admin_index.html', {'posts': posts, 'usuario': usuario})
#     else:
#         posts = Post.objects.all()
#         return render(request, 'blog/index.html', {'posts': posts, 'usuario': usuario})





from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.models import Usuario
from blog.models import Post, Categoria   
from django.utils import timezone
from django.db import models
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password

def index(request):
    # Si no hay sesión activa, mandamos al login
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    usuario = Usuario.objects.get(id=usuario_id)
    posts = Post.objects.all().order_by('-fecha_creacion')

    # Si es admin → usa plantilla admin_index
    if usuario.es_admin:
        return render(request, 'blog/admin_index.html', {
            'usuario': usuario,
            'posts': posts
        })

    # Si es usuario normal → usa plantilla index
    return render(request, 'blog/index.html', {
        'usuario': usuario,
        'posts': posts
    })


def crear_post(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    usuario = Usuario.objects.get(id=usuario_id)
    if not usuario.es_admin:
        messages.error(request, "No tienes permisos para crear posts.")
        return redirect('index')

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        contenido = request.POST.get('contenido')
        categoria_nombre = request.POST.get('categoria')

        if not titulo or not contenido or not categoria_nombre:
            messages.error(request, "Todos los campos son obligatorios.")
        else:
            # 🔧 Buscar o crear la categoría
            categoria, _ = Categoria.objects.get_or_create(nombre=categoria_nombre)

            # 🔧 Crear el post
            Post.objects.create(
                titulo=titulo,
                contenido=contenido,
                categoria=categoria,  # ← ahora es una instancia real
                fecha_creacion=timezone.now(),
                 # si tu modelo tiene campo autor
            )

            messages.success(request, "Post creado exitosamente.")
            return redirect('admin_index')

    categorias = Categoria.objects.all()
    return render(request, 'blog/admin_newpost.html', {
        'usuario': usuario,
        'categorias': categorias
    })


def editar_post(request, post_id):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    usuario = Usuario.objects.get(id=usuario_id)
    if not usuario.es_admin:
        messages.error(request, "No tienes permisos para editar posts.")
        return redirect('index')

    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        post.titulo = request.POST.get('titulo')
        post.contenido = request.POST.get('contenido')
        post.categoria = request.POST.get('categoria')
        post.save()
        messages.success(request, "Post actualizado correctamente.")
        return redirect('admin_index')

    return render(request, 'blog/admin_editar.html', {'post': post, 'usuario': usuario})


def eliminar_post(request, post_id):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        return redirect('login_usuario')

    usuario = Usuario.objects.get(id=usuario_id)
    if not usuario.es_admin:
        messages.error(request, "No tienes permisos para eliminar posts.")
        return redirect('index')

    post = get_object_or_404(Post, id=post_id)
    post.delete()
    messages.success(request, "Post eliminado correctamente.")
    return redirect('admin_index')

def lista_usuarios(request):
    usuarios = Usuario.objects.all().order_by('-fecha_creacion')

    return render(request, 'accounts/admin_lista.html', {'usuarios': usuarios})



def detalle_usuario(request, user_id):
    usuario = get_object_or_404(Usuario, id=user_id)

    if request.method == 'POST':
        es_admin = request.POST.get('es_admin') == 'on'
        usuario.es_admin = es_admin
        usuario.save()
        messages.success(request, "Estado de administrador actualizado correctamente.")
        return redirect('lista_usuarios')

    return render(request, 'accounts/admin_datosuser.html', {'usuario': usuario})




#
def crear_usuario(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        apellido = request.POST.get('apellido', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('contraseña', '').strip()
        es_admin = request.POST.get('es_admin') == 'on'

        # Validaciones básicas
        if not nombre or not apellido or not email or not password:
            messages.error(request, "Todos los campos son obligatorios.")
        else:
            Usuario.objects.create(
                nombre=nombre,
                apellido=apellido,
                email=email,
                contraseña=make_password(password),
                es_admin=es_admin
            )
            messages.success(request, "Usuario creado correctamente.")
            return redirect('lista_usuarios')

    return render(request, 'accounts/admin_newuser.html')




def eliminar_usuario(request, user_id):
    usuario = get_object_or_404(Usuario, id=user_id)
    usuario.delete()
    return redirect('lista_usuarios')

def about_me(request):
    return render(request, 'blog/about_me.html')