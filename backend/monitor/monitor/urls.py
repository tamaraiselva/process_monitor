from django.contrib import admin
from django.urls import path
from processes import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.index, name="index"),
    path("api/processes/ingest/", views.ingest_processes, name="ingest"),
    path("api/processes/latest/<str:hostname>/", views.latest_snapshot, name="latest"),
    path("api/hosts/", views.list_hosts, name="hosts"),
]
