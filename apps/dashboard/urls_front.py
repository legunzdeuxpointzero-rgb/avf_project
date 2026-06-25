from django.urls import path
from . import views

app_name = 'front'

urlpatterns = [
    path('', views.AccueilView.as_view(), name='accueil'),
    path('a-propos/', views.AProposView.as_view(), name='a_propos'),
    path('velos/', views.VelosPublicView.as_view(), name='velos'),
    path('tarifs/', views.TarifsView.as_view(), name='tarifs'),
    path('comment-ca-marche/', views.CommentView.as_view(), name='comment'),
    path('faq/', views.FAQView.as_view(), name='faq'),
    path('contact/', views.ContactView.as_view(), name='contact'),
]
