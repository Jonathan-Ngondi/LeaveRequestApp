from django.test import TestCase
from django.urls import reverse
from django.conf import settings
from .models import LeaveRequest, Employee



class LeaveRequestCRUDTests(TestCase):

    def setUp(self):
        self.employee1 = Employee.objects.create(
            first_name="John",
            last_name="Wayne",
            email="johnwayne@gmail.com"
        )

        self.employee2 = Employee.objects.create(
            first_name="Jane",
            last_name="Doe",
            email="janedoe@gmail.com"
        )
        
        self.employee3 = Employee.objects.create(
            first_name="Alex",
            last_name="Kariuki",
            email="alexkariuki@gmail.com"
        )

        self.leave_request_john = LeaveRequest.objects.create(
            employee=self.employee1,
            start_date="2025-12-01",
            end_date="2025-12-10",
            reason="Normal Leave"
        )

        self.leave_request_jane = LeaveRequest.objects.create(
            employee=self.employee2,    
            start_date="2026-01-01",
            end_date="2026-01-05",
            reason="Sick Leave"
        )

        self.leave_request_alex = LeaveRequest.objects.create(
            employee=self.employee3,
            start_date="2025-11-21",
            end_date="2025-11-21",
            reason="Sick Leave"
        )

    def test_leave_request_model(self):
        self.assertEqual(self.leave_request_john.employee.first_name, "John")
        self.assertEqual(self.leave_request_jane.reason, "Sick Leave")
        self.assertEqual(self.leave_request_alex.employee.email, "alexkariuki@gmail.com")

        
    def test_leave_request_list_view(self):
        response = self.client.get(reverse("requests:leave_request_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jane Doe")
        self.assertTemplateUsed(response, "requests/leave_request_list.html")
    
    def test_leave_request_create_view(self):
        response = self.client.post(reverse("requests:leave_request_create"),
                {
                    "employee": self.employee3.id,
                    "start_date": "2025-12-15",
                    "end_date": "2025-12-20",
                    "reason": "Normal Leave"
                })
        self.assertEqual(response.status_code, 302)
        new_leave_request = LeaveRequest.objects.get(employee=self.employee3, start_date="2025-12-15")
        self.assertIsNotNone(new_leave_request)
    
    def test_leave_request_update_view(self):
        response = self.client.post(reverse("requests:leave_request_update", args=[self.leave_request_john.id]),
                {
                    "employee": self.employee1.id,
                    "start_date": "2025-12-05",
                    "end_date": "2025-12-15",
                    "reason": "Sick Leave"
                })
        self.assertEqual(response.status_code, 302)
        updated_leave_request = LeaveRequest.objects.get(id=self.leave_request_john.id)
        self.assertEqual(updated_leave_request.start_date.strftime("%Y-%m-%d"), "2025-12-05")
        self.assertEqual(updated_leave_request.reason, "Sick Leave")