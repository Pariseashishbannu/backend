from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from apps.parishes.models import Parish, Diocese, Deanery
from .models import PastoralReport
from datetime import date

User = get_user_model()

class PastoralReportTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client.force_authenticate(user=self.user)
        
        self.diocese = Diocese.objects.create(name="Test Diocese", bishop_name="Bishop Test")
        self.deanery = Deanery.objects.create(name="Test Deanery", diocese=self.diocese, dean_name="Fr Dean")
        self.parish = Parish.objects.create(
            name="Test Parish", 
            address="123 Church St", 
            deanery=self.deanery,
            parish_priest_name="Fr Priest"
        )

    def test_create_report_model(self):
        report = PastoralReport.objects.create(
            parish=self.parish,
            month=date(2023, 10, 1),
            masses_count=10,
            submitted_by=self.user
        )
        self.assertEqual(report.masses_count, 10)
        self.assertEqual(str(report), f"Report {date(2023, 10, 1)} - Test Parish")

    def test_api_list_reports(self):
        PastoralReport.objects.create(
            parish=self.parish,
            month=date(2023, 10, 1),
            masses_count=5,
            submitted_by=self.user
        )
        url = reverse('pastoralreport-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

