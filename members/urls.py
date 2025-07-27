
from django.urls import path
from .views import UserRegisterview, UserEditview, PasswordsChangeView, showProfileView, EditProfileview,CreateProfileView
from django.contrib.auth import views as auth_views
from .import views
urlpatterns = [
    path('register/', UserRegisterview.as_view(), name= "register"),
    path('edit_profile/', UserEditview.as_view(), name= "edit_profile"),
    path('password/',PasswordsChangeView.as_view(template_name='registration/password_change.html')),
    path('password_sucess/', views.password_sucess,name='password_success'),
    path('profile/<int:pk>/', showProfileView.as_view(), name='profile'),
    path('profile/edit/<int:pk>/', EditProfileview.as_view(), name='Edit_Profiles'),
    path('create_profile/', CreateProfileView.as_view(), name='create_profile'),
]

   
    
    
    