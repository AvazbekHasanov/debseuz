from django import forms

from main.models import Comment, FormRequest


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('name', 'email', 'content')


class ContactForm(forms.ModelForm):
    class Meta:
        model = FormRequest
        fields = ('name', 'email', 'subject', 'message')


class SearchForm(forms.Form):
    search = forms.CharField(max_length=255)
