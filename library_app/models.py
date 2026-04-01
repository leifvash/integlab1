from django.db import models
from student_app.models import Student

class Fine(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=20, choices=[("unpaid", "Unpaid"), ("paid", "Paid")])

    def __str__(self):
        return f"{self.student.name} - {self.status} fine: {self.amount}"