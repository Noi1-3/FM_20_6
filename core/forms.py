from django import forms

class AppReviewForm(forms.Form):
    nickname = forms.CharField(max_length=100)
    email = forms.EmailField()
    rating = forms.ChoiceField(choices=[(i, str(i)) for i in range(1, 6)])
    experience = forms.CharField(widget=forms.Textarea)

class BookReviewForm(forms.Form):
    nickname = forms.CharField(max_length=100)
    rating = forms.IntegerField(min_value=0, max_value=100)
    review = forms.CharField(widget=forms.Textarea)
    has_spoilers = forms.BooleanField(required=False)

class PersonSearchForm(forms.Form):
    full_name = forms.CharField(max_length=255, required=False)
    city = forms.CharField(max_length=100, required=False)