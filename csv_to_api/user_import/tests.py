from django.test import TestCase, Client
from django.urls import reverse
from io import  BytesIO, StringIO
import csv

class CsvUploadTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('user')

    def create_csv_file(self, rows):
        text_file = StringIO()
        writer = csv.writer(text_file)
        writer.writerow(["name", "email", "age"])
        for row in rows:
            writer.writerow(row)
        text_file.seek(0)

        csv_bytes = BytesIO(text_file.getvalue().encode('utf-8'))
        csv_bytes.name = 'test.csv'
        return csv_bytes

    def test_valid_csv(self):
        csv_file = self.create_csv_file([
            ["John Doe", "john@example.com", "30"],
            ["Jane Smith", "jane@example.com", "25"],
            ["Ram Doe", "ram@example.com", "50"],
            ["Ebin Jane", "ebin@example.com", "60"]
        ])

        response = self.client.post(self.url, {'file': csv_file})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['valid'], 4)
        self.assertEqual(data['rejected'], 0)

    def test_invalid_csv(self):
        csv_file = self.create_csv_file([
            ["", "john@example.com", "30"],
            ["Jane Smith", "janeexample.com", "255"],
            ["Ram Doe", "ramexample.com", "50"],
            ["Ebin Jane", "ebin@example.com", "160"]
        ])

        response = self.client.post(self.url, {'file': csv_file})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['valid'], 0)
        self.assertEqual(data['rejected'], 4)

    def test_half_valid_csv(self):
        csv_file = self.create_csv_file([
            ["John Doe", "john@example.com", "30"],
            ["Jane Smith", "jane@example.com", "25"],
            ["Ram Doe", "ramexample.com", "50"],
            ["Ebin Jane", "ebin@example.com", "160"]
        ])

        response = self.client.post(self.url, {'file': csv_file})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['valid'], 2)
        self.assertEqual(data['rejected'], 2)

    def test_empty_name(self):
        csv_file = self.create_csv_file([
            ["", "john@example.com", "30"],
        ])
        response = self.client.post(self.url, {'file': csv_file})
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['valid'], 0)
        self.assertEqual(data['rejected'], 1)

        row = data['data'][0]
        self.assertFalse(row['valid'])
        self.assertEqual(row['errors'][0], 'Name is empty.')

    def test_invalid_email(self):
        csv_file = self.create_csv_file([
            ["John Doe", "johnexample.com", "30"],
        ])
        response = self.client.post(self.url, {'file': csv_file})
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['valid'], 0)
        self.assertEqual(data['rejected'], 1)

        row = data['data'][0]
        self.assertFalse(row['valid'])
        self.assertEqual(row['errors'][0], 'Invalid email.')

    def test_invalid_age(self):
        csv_file = self.create_csv_file([
            ["John Doe", "john@example.com", "160"],
        ])
        response = self.client.post(self.url, {'file': csv_file})
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['valid'], 0)
        self.assertEqual(data['rejected'], 1)

        row = data['data'][0]
        self.assertFalse(row['valid'])
        self.assertEqual(row['errors'][0], 'Age must be between 0 and 120.')






