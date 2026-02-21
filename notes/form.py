from django import forms
from django.core.exceptions import ValidationError
from django.conf import settings
from .models import Notes


class NotesForm(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ('title', 'text')
        labels = {
            'text': 'Write your thoughts here'
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control my-5'}),
            'text': forms.Textarea(attrs={'class': 'form-control mb-3'})
        }

    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data.get("title", "").lower()
        text = cleaned_data.get("text", "").lower()

        if settings.IS_CODESPACE:
            allowed = settings.ALLOWED_TOPICS

            if not any(word in title or word in text for word in allowed):
                raise ValidationError(
                    "Only Django-related technical notes are allowed in Codespaces."
                )

        return cleaned_data
