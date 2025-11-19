from django.urls import path
from . import views

app_name = "requests"

urlpatterns = [
    path("", views.LeaveRequestListView.as_view(), name="leave_request_list"),
    path("create/", views.LeaveRequestCreateView.as_view(), name="leave_request_create"),
    path("update/<int:pk>/", views.LeaveRequestUpdateView.as_view(), name="leave_request_update")
]