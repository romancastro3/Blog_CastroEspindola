# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth import login
# from accounts.forms import UsuarioForm, LoginForm  # ✅ Importar UsuarioForm también
# from accounts.models import Usuario

# def registrar_usuario(request):
#     if request.method == 'POST':
#         form = UsuarioForm(request.POST)
#         if form.is_valid():
#             email = form.cleaned_data['email']

#             if Usuario.objects.filter(email=email).exists():
#                 messages.error(request, 'El correo ya está registrado. Intenta iniciar sesión.')
#             else:
#                 form.save()
#                 messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
#                 return redirect('login_usuario')
#     else:
#         form = UsuarioForm()
    
#     return render(request, 'accounts/registrar_usuario.html', {'form': form})

# def login_usuario(request):
#     if request.method == 'POST':
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             email = form.cleaned_data['email']
#             contraseña = form.cleaned_data['contraseña']

#             try:
#                 usuario = Usuario.objects.get(email=email)
#                 if usuario.contraseña == contraseña:  # <-- comparación directa
#                     request.session['usuario_id'] = usuario.id
#                     request.session['usuario_nombre'] = usuario.nombre
#                     messages.success(request, f'¡Bienvenido {usuario.nombre}!')
#                     return redirect('index')
#                 else:
#                     messages.error(request, 'Correo o contraseña incorrectos.')
#             except Usuario.DoesNotExist:
#                 messages.error(request, 'Correo o contraseña incorrectos.')
#     else:
#         form = LoginForm()

#     return render(request, 'accounts/login.html', {'form': form})

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Usuario
from .forms import UsuarioForm, LoginForm

def registrar_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            if Usuario.objects.filter(email=email).exists():
                messages.error(request, 'El correo ya está registrado.')
                return redirect('registrar_usuario')

            usuario = form.save(commit=False)
            usuario.contraseña = make_password(form.cleaned_data['contraseña'])
            usuario.es_admin = False
            usuario.save()

            messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
            return redirect('login_usuario')
    else:
        form = UsuarioForm()

    return render(request, 'accounts/registrar_usuario.html', {'form': form})


def login_usuario(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            contraseña = form.cleaned_data['contraseña']

            try:
                usuario = Usuario.objects.get(email=email)
            except Usuario.DoesNotExist:
                messages.error(request, 'Correo no registrado.')
                return redirect('login_usuario')

            if check_password(contraseña, usuario.contraseña):
                request.session['usuario_id'] = usuario.id
                request.session['usuario_nombre'] = usuario.nombre
                request.session['es_admin'] = usuario.es_admin

                if usuario.es_admin:
                    messages.success(request, 'Bienvenido, administrador.')
                    return redirect('admin_index')
                else:
                    messages.success(request, f'Bienvenido {usuario.nombre}!')
                    return redirect('index')
            else:
                messages.error(request, 'Contraseña incorrecta.')
                return redirect('login_usuario')
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_usuario(request):
    request.session.flush()
    messages.success(request, 'Sesión cerrada correctamente.')
    return redirect('login_usuario')



# Para registro


# Para login
