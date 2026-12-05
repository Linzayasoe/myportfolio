from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=150, required=False)
    message = forms.CharField(max_length=3000, widget=forms.Textarea)

    # Spam trap: this field is hidden on the page. People leave it empty, bots fill it in.
    website = forms.CharField(required=False)
