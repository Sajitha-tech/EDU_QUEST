from django.urls import path
from .views import *

urlpatterns = [
    
    path('',home,name='home'),
    path('signup/', signup, name='signup'),
    path('login/', login_view, name='login'),
    path("forgot-password/", forgot_password, name="forgot_password"),
path("verify-otp/", verify_otp, name="verify_otp"),
path("reset-password/", reset_password, name="reset_password"),
 path('logout/',logout, name='logout'),
]


