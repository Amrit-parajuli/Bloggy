from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView , DetailView, CreateView, UpdateView, DeleteView
from .models import post, categories, Comment
from .forms import postform, Editpost, Comments
from django.urls import reverse_lazy, reverse
from django.http import HttpResponseRedirect
# Create your views here.
#def home (request):
    #return render(request,'home.html')

def likeview(request,pk):
    Post = get_object_or_404(post, id=request.POST.get('post_id'))
    liked= False
    if Post.like.filter(id= request.user.id).exists():
        Post.like.remove(request.user)
        liked=False
    else:
        liked=True
        Post.like.add(request.user)
    return HttpResponseRedirect(reverse('article-detail', args=[str(pk)]))
class Homeview(ListView):
    model= post
    template_name= 'home.html'
    ordering=['-id']

    def get_context_data(self, *args, **kwargs):
        cat_menu=categories.objects.all()
        context=super(Homeview,self).get_context_data(*args, *kwargs)
        context["cat_menu"]=cat_menu
        return context

def category(request,cats):
    category_post=post.objects.filter(categories__iexact= cats.replace('-',' '))
    return render(request,'category.html',{'cats':cats.replace('-',' ').title() , 'category_post': category_post})

class Articleview(DetailView):
    model= post
    template_name='article.html'
    def get_context_data(self, *args, **kwargs):
        stuff= get_object_or_404(post, id=self.kwargs['pk'])
        context= super().get_context_data(*args,**kwargs)
        total_likes= stuff.total_likes()

        liked= False
        if stuff.like.filter(id=self.request.user.id).exists():
            liked=True
        context['liked']= liked
        context['total_likes']= total_likes
        return context
class addpostview(CreateView):
    model= post
    form_class=postform
    template_name='addpost.html'
    #fields = '__all__'
class CommentView(CreateView):
    model= Comment
    form_class=Comments
    template_name='add_comment.html'
    def form_valid(self, form):
        form.instance.Post_id = self.kwargs['pk']
        return super(CommentView, self).form_valid(form)
    def get_success_url(self):
        return reverse_lazy('article-detail', kwargs={'pk': self.kwargs['pk']})

    
class addcategoriesview(CreateView):
    model=categories 
    #form_class=postform
    template_name='add_categories.html'
    fields = '__all__'
class updateview(UpdateView):
    model= post
    form_class=Editpost
    template_name='update.html'
    #fields=['title','body']
class deleteview(DeleteView):
    model = post
    template_name= 'deleteview.html'
    success_url=reverse_lazy('home')