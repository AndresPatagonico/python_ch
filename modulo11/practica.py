from django import forms
from django.contrib.auth.forms import UserCreationForm
# IMPORTANTE: Necesitas el modelo User de django.contrib.auth.models
from django.contrib.auth.models import User

# TODO: Crea la clase RegistroUsuarioForm que herede de UserCreationForm
class RegistroUsuarioForm(UserCreationForm):
    
    # TODO: Configura la clase Meta
    class Meta:
        # Indica el modelo (User)
        class Meta:
        # Define los campos (fields). 
        # Queremos: los de UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')
            model = User
            fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')


# Ejemplo de uso en una vista de registro
def registro_view(request):
    # TODO: Verificar si el método de la petición es POST
    if request.method == 'POST':
        
        # TODO: Crear una instancia de RegistroUsuarioForm usando los datos enviados en request.POST
        form = RegistroUsuarioForm(request.POST)
        
        # TODO: Validar el formulario
        if form.is_valid():
            
            # TODO: Guardar el formulario para crear el usuario en la base de datos de forma segura
            form.save()