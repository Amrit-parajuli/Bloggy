from django import forms
from .models import post, categories,Comment
choices= categories.objects.all().values_list('create_categoriesies','create_categoriesies')
choice_list=[]
for items in choices:
    choice_list.append(items)

class postform(forms.ModelForm):
    class Meta:
        model= post
        fields = ('title', 'author','categories','body', 'snippet', 'image' )
        widgets= {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control', 'value':'', 'id':'authors', 'type':'hidden'}),
            'categories': forms.Select(choices=choice_list, attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control'}),
            'snippet': forms.Textarea(attrs={'class': 'form-control'}),  
        }
class Editpost(forms.ModelForm):
    class Meta:
        model= post
        fields = ('title', 'body','snippet', 'image')

        widgets= {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            #'author': forms.Select(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control'}),
            'snippet': forms.Textarea(attrs={'class': 'form-control'}),
        }
class Comments(forms.ModelForm):
    class Meta:
        model= Comment
        fields = ('name', 'body')

        widgets= {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            #'author': forms.Select(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control'}),
            
        }
