# angelo/forms.py

from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        label="Name",
        max_length=120,
        widget=forms.TextInput(attrs={"class": "contact-input"})
    )

    email = forms.EmailField(
        label="E-Mail",
        widget=forms.EmailInput(attrs={"class": "contact-input"})
    )

    subject = forms.CharField(
        label="Betreff",
        max_length=160,
        widget=forms.TextInput(attrs={"class": "contact-input"})
    )

    message = forms.CharField(
        label="Nachricht",
        widget=forms.Textarea(attrs={
            "class": "contact-input",
            "rows": 7,
        })
    )

    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "autocomplete": "off",
            "tabindex": "-1",
        })
    )