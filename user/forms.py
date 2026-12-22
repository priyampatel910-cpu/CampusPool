from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, UserChangeForm, AdminUserCreationForm
from .models import User
from django import forms
from django.core.exceptions import ValidationError

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        help_text="f20xxxxxx@pilani.bits-pilani.ac.in"
        )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('first_name', 'last_name', 'email',)

    def clean_email(self):

        email = self.cleaned_data.get('email').strip().lower()

        username = email.split('@')[0]

        if len(username) != 9 or not username.startswith('f') or not username[1:].isdigit():
            raise ValidationError('Email format must strictly be fYYYYXXXX@pilani.bits-pilani.ac.in')

        if not email.endswith('@pilani.bits-pilani.ac.in'):
            raise ValidationError('You can only continue with a BITS Pilani email.')

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError('A user with this email already exists.')

        joining_year = int(username[1:5])

        if joining_year < 2022 or joining_year >2026:
            raise ValidationError('The joining year on the email is not valid.')

        return email


class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label="BITS Email",
        widget=forms.EmailInput(
            attrs={
                "placeholder": 'fYYYYXXXX@pilani.bits-pilani.ac.in',
                "autocomplete": "email",
            }
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Enter your password",
                "autocomplete": "current-password",
            }
        ),
    )

class CustomAdminUserCreationForm(AdminUserCreationForm):
    class Meta(AdminUserCreationForm.Meta):
        model=User
        fields=(
            'username',
            'email',
        )
