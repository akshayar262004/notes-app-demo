import unittest
from app import app

class HomePageTest(unittest.TestCase):
    def test_homepage_loads(self):
        with app.test_client() as client:
            response = client.get("/")

            self.assertEqual(response.status_code, 200)
            self.assertIn("Demo version 2", response.get_data(as_text=True))