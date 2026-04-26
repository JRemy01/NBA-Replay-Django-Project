#from .views import *
from . import views
from django.conf.urls.static import static
from django.conf import settings

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("",views.my_view,name="Homes"),
#    path("Replay/",views.replay,name='Game-Replay'),
    #path("watch/",views.watch,name='video-page'),
    path("Replay/",views.content, name='replay'),
    path("Replay/<int:pk>/",views.watch, name='watch')
]
