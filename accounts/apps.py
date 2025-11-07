from django.apps import AppConfig
from django.contrib.auth.hashers import make_password

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        from .models import Usuario
        try:
            # Creamos el admin si no existe
            if not Usuario.objects.filter(email='admin@gmail.com').exists():
                Usuario.objects.create(
                    nombre='Admin',
                    apellido='Principal',
                    email='admin@gmail.com',
                    contraseña=make_password('admin123'),
                    es_admin=True
                )
        except Exception as e:
            # Evita errores durante migraciones o inicialización
            print(f"⚠️ No se pudo crear el usuario admin: {e}")
