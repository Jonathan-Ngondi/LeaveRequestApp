from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import LeaveRequestForm
from .models import LeaveRequest


class LeaveRequestListView(ListView):
    model = LeaveRequest
    template_name = "requests/leave_request_list.html"
    context_object_name = "leave_requests"

class LeaveRequestCreateView(CreateView):
    model = LeaveRequest
    template_name = "requests/leave_request_form.html"
    form_class = LeaveRequestForm
    success_url = reverse_lazy('requests:leave_request_list')

class LeaveRequestUpdateView(UpdateView):
    model = LeaveRequest
    template_name = "requests/leave_request_form.html"
    form_class = LeaveRequestForm
    success_url = reverse_lazy('requests:leave_request_list')    
