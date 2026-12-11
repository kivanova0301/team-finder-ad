from urllib.parse import urlparse

from django import forms

from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = (
            'name',
            'description',
            'github_url',
            'status',
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].choices = [
            (Project.STATUS_OPEN, 'Открыт'),
            (Project.STATUS_CLOSED, 'Закрыт'),
        ]

    def clean_github_url(self):
        github_url = self.cleaned_data['github_url']

        if github_url:
            parsed_url = urlparse(github_url)

            if parsed_url.hostname not in ('github.com', 'www.github.com'):
                raise forms.ValidationError(
                    'Ссылка должна вести на GitHub.'
                )

        return github_url
