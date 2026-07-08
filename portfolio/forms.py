from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(label="お名前", max_length=100)
    email = forms.EmailField(label="メールアドレス")
    message = forms.CharField(label="メッセージ", widget=forms.Textarea)
    # Honeypot: humans leave this blank; bots fill it in
    website = forms.CharField(required=False, widget=forms.HiddenInput)
