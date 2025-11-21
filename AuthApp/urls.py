from django.urls import path
from .views import CommonView

urlpatterns = [
    path('companies/', CommonView.as_view(), name='companies_list'),
    path('companies/<int:id>/', CommonView.as_view(), name='ccompanies_process'),
]