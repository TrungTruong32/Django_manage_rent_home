"""
URL configuration for manage_rent_home project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include, re_path
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add/', include('rent_record.urls')),
    # The admin used to be mounted at the root too (duplicate 'admin' namespace, urls.W005).
    # Send the root and old root-level admin links to /admin/ instead.
    re_path(r'^(?!admin(/|$)|add(/|$))(?P<rest>.*)$', RedirectView.as_view(url='/admin/%(rest)s', query_string=True)),
]
