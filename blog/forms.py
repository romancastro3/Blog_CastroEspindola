from accounts.forms import LoginForm
from django import forms
from blog.models import Post



class BusquedaPostForm(forms.Form):
    """Formulario para buscar publicaciones por título o categoría."""
    consulta = forms.CharField(
        label='Buscar Post',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar por título o categoría...'
        })
    )
