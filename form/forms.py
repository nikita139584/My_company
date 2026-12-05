
from django import forms


class RegistrationForm(forms.Form):
    username = forms.CharField(
        label='Логін',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введіть логін',
            'autocomplete': 'username',
        }),
    )

    email = forms.EmailField(
        label='Email',
        max_length=254,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'name@example.com',
            'autocomplete': 'email',
        }),
    )

    password = forms.CharField(
        label='Пароль',
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Мінімум 8 символів',
            'autocomplete': 'new-password',
        }),
    )

    password_confirm = forms.CharField(
        label='Підтвердження пароля',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Повторіть пароль',
            'autocomplete': 'new-password',
        }),
    )

    def clean_username(self):
        return self.cleaned_data['username'].strip()

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')

        if password and password_confirm and password != password_confirm:
            self.add_error(
                'password_confirm',
                'Паролі не збігаються.'
            )

        return cleaned_data


class LoginForm(forms.Form):
    identifier = forms.CharField(
        label='Логін або email',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введіть логін або email',
            'autocomplete': 'username',
        }),
    )

    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введіть пароль',
            'autocomplete': 'current-password',
        }),
    )
