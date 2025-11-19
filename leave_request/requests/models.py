from django.db import models
from django.core.exceptions import ValidationError
from datetime import date, timedelta


def validate_start_date(value):
    if value < date.today():
        raise ValidationError("The start date for a leave request cannot be in the past.")

class LeaveTypeChoices(models.TextChoices):
    SICK = "Sick Leave", "Sick Leave"
    NORMAL = "Normal Leave", "Normal Leave"

class Employee(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    ##TODO: Add a ManyToMany field for leave requests in case we want to track an employee's leave history.

    def __str__(self):
        return f"{self.first_name},{self.last_name}"

class LeaveRequest(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    start_date = models.DateField(validators=[validate_start_date])
    end_date = models.DateField()
    reason = models.CharField(choices=LeaveTypeChoices.choices)

    def clean(self):
        super().clean()

        ## I've written a simple validation for making sure the end date is not earlier than the start date.
        if self.start_date and self.end_date:
            if self.end_date < self.start_date:
                raise ValidationError(
                    {'end_date': ("End date cannot be earlier than start date.")}
                )
        ## TODO: Add a validation for ovelapping leave requests for the same employee.
    
    def calculate_business_days(self):
        number_of_weekends = self.calculate_weekends(self.start_date, self.end_date)
        number_of_days = (self.end_date - self.start_date).days + 1 - number_of_weekends
        return number_of_days

    def calculate_weekends(self, start_date, end_date):
        weekend_count = 0
        current_date = start_date
        while current_date <= end_date:
            if current_date.weekday() == 5 or current_date.weekday() == 6:
                weekend_count += 1
            current_date += timedelta(days=1)
        return weekend_count

    def __str__(self):
        return f"{self.employee.first_name} {self.employee.last_name} - {self.reason} from {self.start_date} to {self.end_date}"


