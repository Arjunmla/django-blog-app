from django import forms
from .models import Blog
from .models import Profile

class Blogform(forms.ModelForm):
    class Meta:
        model=Blog
        fields="__all__"

        widgets={
            "title":forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Enter blog title"
                }
            ),
            "author":forms.TextInput(
                attrs={
                "class":"form-control",
                "placeholder":"Enter author name"
                }
            ),
            "category":forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Category of the Blog"
                }
            ),
            "content":forms.Textarea(
                           attrs = {
                               "class":"form-control",
                               "rows": 6, 
                               "placeholder":"Write Blog Content"
                           }
                       ),
            "image":forms.FileInput(
                attrs={
                    "class":"form-control"

                }
            ),
            "status":forms.Select(
                attrs={
                    "class":"form-control"
                }
            ),

        }

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image']

