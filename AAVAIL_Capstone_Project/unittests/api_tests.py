import unittest
import json
from app import app

class ApiTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_predict_endpoint(self):
        # اختبار إرسال بيانات لدولة وتاريخ معين
        payload = {"country": "United Kingdom", "year": 2026, "month": 5, "day": 4}
        response = self.app.post('/predict', data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('prediction', response.json)

if __name__ == '__main__':
    unittest.main()