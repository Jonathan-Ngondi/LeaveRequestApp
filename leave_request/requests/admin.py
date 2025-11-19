from django.contrib import admin
from .models import Employee, LeaveRequest


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email')
    search_fields = ('first_name', 'last_name', 'email')

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ('employee', 'start_date', 'end_date', 'reason', 'calculate_business_days')
    search_fields = ('employee__first_name', 'employee__last_name', 'reason')
    list_filter = ('reason', 'start_date', 'end_date')
