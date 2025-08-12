from django.contrib.auth.views import LogoutView
from django.urls import path

urlpatterns = [
    # ...existing urls...
    path('logout/', LogoutView.as_view(next_page='/login/', logout_on_get=True), name='logout'),
]