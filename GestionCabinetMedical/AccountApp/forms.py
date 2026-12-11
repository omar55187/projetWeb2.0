from django import forms

from AccountApp.models import Doctor


class DoctorCreationForm(forms.ModelForm):
    password = forms.CharField(
        label='Mot de passe',
        min_length=8,
        widget=forms.PasswordInput,
        help_text='8 caractères minimum.',
    )

    class Meta:
        model = Doctor
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'license_number',
            'phone',
            'speciality',
        )
        help_texts = {
            'username': "Identifiant utilisé pour la connexion.",
            'license_number': '6 caractères exactement.',
            'phone': '8 à 15 chiffres, avec + facultatif au début.',
        }
        widgets = {
            'speciality': forms.CheckboxSelectMultiple,
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = "Nom d'utilisateur"
        self.fields['first_name'].label = 'Prénom'
        self.fields['last_name'].label = 'Nom'
        self.fields['email'].label = 'Adresse e-mail'
        self.fields['license_number'].label = 'Numéro de licence'
        self.fields['phone'].label = 'Téléphone'
        self.fields['speciality'].label = 'Spécialité(s)'

    def save(self, commit=True):
        doctor = super().save(commit=False)
        doctor.set_password(self.cleaned_data['password'])
        if commit:
            doctor.save()
            self.save_m2m()
        return doctor
