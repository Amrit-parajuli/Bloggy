
from django.urls import path
from .views import Homeview,Articleview,addpostview,updateview,deleteview,addcategoriesview,category,likeview,CommentView
urlpatterns = [
    path('', Homeview.as_view(), name="home"),
    path('article/<int:pk>', Articleview.as_view(), name="article-detail"),
    path('createblog/', addpostview.as_view(), name="createpost"), 
    path('Add_category/', addcategoriesview.as_view(), name="add-categories"),  
    path('edit/article/<int:pk>',updateview.as_view(),name="editpost"),
    path('edit/<int:pk>/remove',deleteview.as_view(),name="deletepost"),
    path('category/<str:cats>',category, name='categories'),
    path('like/<int:pk>',likeview, name='like_post'),
    path('article/<int:pk>/comment', CommentView.as_view(), name="add_comment"), 
]

   
    
    
    