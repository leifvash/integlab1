import requests
from rest_framework.response import Response
from rest_framework.views import APIView

class IntegrationView(APIView):
    def get(self, request, student_id):
        student = requests.get(f"http://127.0.0.1:8000/api/students/{student_id}/").json()
        fines = requests.get(f"http://127.0.0.1:8000/api/fines/?student={student_id}").json()
        payments = requests.get(f"http://127.0.0.1:8000/api/payments/?student={student_id}").json()

        consolidated = {
            "student": student,
            "library": fines,
            "payment": payments
        }
        return Response(consolidated)