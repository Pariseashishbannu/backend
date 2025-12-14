from rest_framework.test import APITestCase
from rest_framework import status
from apps.users.models import User

class ApiEndpointTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_superuser('admin', 'admin@example.com', 'password123')
        self.client.force_authenticate(user=self.user)

    def test_endpoints_status(self):
        endpoints = [
            'users', 'roles', 'dioceses', 'deaneries', 'parishes',
            'families', 'parishioners', 'sacraments', 'reports', 'donations'
        ]
        
        for endpoint in endpoints:
            url = f'/api/v1/{endpoint}/'
            response = self.client.get(url)
            self.assertEqual(response.status_code, status.HTTP_200_OK, f"Failed for {endpoint}")
            print(f"{endpoint}: OK")

