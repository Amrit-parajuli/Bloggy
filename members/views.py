from django.shortcuts import render , get_object_or_404
from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, PasswordChangeForm
from .forms import EditUserForm, PasswordChangingForm, ProfileForm, RegistrationForm
from blogg.models import profile    
from django.urls import reverse_lazy
# Create your views here.
class CreateProfileView(CreateView):
    model= profile
    template_name= 'registration/create_profile.html'
    form_class= ProfileForm
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super(CreateProfileView, self).form_valid(form)
class EditProfileview(UpdateView):
    model = profile
    
    template_name = 'registration/edit_profile.html'
    fields= ['user','profile_image', 'bio',  'facebook', 'twitter', 'instagram']
    success_url = reverse_lazy('home')
    
    def get_object(self):
        return get_object_or_404(profile, id=self.kwargs['pk'])
class showProfileView(DetailView):
    model = profile
    template_name = 'registration/profile.html'
    def get_context_data(self, *args, **kwargs):
        users= profile.objects.all()
        context = super(showProfileView, self).get_context_data(*args, **kwargs)
        page_user = get_object_or_404(profile, id=self.kwargs['pk'])
        context['page_user'] = page_user
        return context

class PasswordsChangeView(PasswordChangeView):
    form_class = PasswordChangingForm
    success_url = reverse_lazy('password_success')
    
def password_sucess(request):
    return render(request, 'registration/password_success.html', {})   
 
class UserRegisterview(CreateView):
    form_class= RegistrationForm
    template_name= 'registration/register.html'
    success_url= reverse_lazy('login')
class UserEditview(UpdateView):
    form_class= EditUserForm
    template_name= 'registration/edit_profile_Setting.html'
    success_url= reverse_lazy('home') 
    def get_object(self):
        return self.request.user