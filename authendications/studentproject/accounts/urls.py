from django.urls import path
from.import views
urlpatterns = [
    path('sign/',views.sign_view,name='sign'),
    path('login/',views.login_view,name='login'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('logout/',views.logout_view,name='logout'),
]