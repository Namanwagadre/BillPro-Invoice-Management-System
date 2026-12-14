"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from invoices import views
from django.contrib.auth import views as auth_views
from accounts import views as account_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', views.home, name='home'),
    path('cust_name/', views.show_cust_invoices, name='customer-name'),
    path('invoices/',views.show_invoices,name='invoice-list'),
    path('invoice/add',views.add_invoice,name='add-invoice'),
    path('invoices/create/',views.add_invoice,name='create_invoice'),
    path('invoices/delete/<int:invoice_id>/',views.delete_invoice,name='delete_invoice'),
    path('invoices/update/<int:invoice_id>/', views.update_invoice, name='update_invoice'),
    path('login/',auth_views.LoginView.as_view(template_name = 'accounts/login.html'),name='login'),
    # path('logout/',auth_views.LogoutView.as_view(),name='logout'),
    path('signup/',account_views.signup,name='signup'),
    path('logout/',account_views.logout_view,name='logout'),
    path('download-invoice/<int:invoice_id>/', views.download_invoice, name='download_invoice'),
    path('invoices/paid/<int:invoice_id>/', views.mark_as_paid, name='mark_as_paid'),
]

