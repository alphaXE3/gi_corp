from django.urls import path
from .views import User, home
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', home, name='home'),
    path('user/', User.as_view(), name="user"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
