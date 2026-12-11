from django import forms
from django.contrib.auth.password_validation import validate_password

from .models import User


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        validators=[validate_password],
    )

    class Meta:
        model = User
        fields = ('name', 'surname', 'email', 'password')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = (
            'avatar',
            'name',
            'surname',
            'about',
            'phone',
            'github_url',
        )
        widgets = {
            'avatar': forms.FileInput(
                attrs={'accept': 'image/*'}
            ),
            'about': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()

        if phone:
            if (
                len(phone) != 12
                or not phone.startswith('+7')
                or not phone[1:].isdigit()
            ):
                raise forms.ValidationError(
                    'Введите телефон в формате +79991234567'
                )

            if User.objects.filter(phone=phone).exclude(
                pk=self.instance.pk
            ).exists():
                raise forms.ValidationError(
                    'Этот номер телефона уже используется'
                )

        return phone
