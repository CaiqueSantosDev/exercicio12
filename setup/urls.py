from django.urls import re_path
from app import views  # troque "app" pelo nome real do seu aplicativo

urlpatterns = [
    re_path(r'^produto/(?P<nome>[a-z-]+)/$', views.produto, name='produto'),
]
