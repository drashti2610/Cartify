from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User 
from .models import Product 

class CustomUserCreationForm(UserCreationForm):
    """
    A custom user creation form inheriting from Django's default.
    You can add extra fields here if needed (e.g., email).
    For this example, we'll keep it simple and use the default fields.
    """
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = True
        self.fields['username'].widget.attrs.update({'placeholder': 'Username'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Email Address'})
        self.fields['first_name'].widget.attrs.update({'placeholder': 'First Name'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Last Name'})


class ProductForm(forms.ModelForm):
    """
    A form for creating and updating Product instances.
    It automatically generates fields based on the Product model.
    """
    class Meta:
        model = Product
        fields = ['name', 'description', 'price']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter a brief description'}),
            'name': forms.TextInput(attrs={'placeholder': 'Product Name'}),
            'price': forms.NumberInput(attrs={'step': '0.01', 'placeholder': '0.00'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['price'].label = "Price ($)"
