#from django.urls import path
#from . import views

#urlpatterns = [
 #   path('', views.calculate_marks, name='calculate_marks'),
#]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.calculate_result, name='home'),
]
