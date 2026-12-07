import unittest
import json
from app import app
from chat import get_response


class MentalHealthChatbotTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Chatbot for Mental Health Support", response.data)
        self.assertIn(b"Star (Your Buddy)", response.data)

    def test_predict_endpoint_greeting(self):
        response = self.app.post('/predict',
                                 data=json.dumps({"message": "Hello"}),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn("answer", data)
        self.assertTrue(len(data["answer"]) > 0)
        print("Greeting response:", data["answer"])

    def test_predict_endpoint_anxiety_and_context(self):
        # Step 1: user expresses anxiety
        res1 = self.app.post('/predict',
                             data=json.dumps({"message": "I feel anxious and nervous"}),
                             content_type='application/json')
        self.assertEqual(res1.status_code, 200)
        data1 = json.loads(res1.data)
        print("Anxiety response:", data1["answer"])

        # Step 2: user says yes contextually
        res2 = self.app.post('/predict',
                             data=json.dumps({"message": "yes"}),
                             content_type='application/json')
        self.assertEqual(res2.status_code, 200)
        data2 = json.loads(res2.data)
        print("Contextual 'yes' response:", data2["answer"])
        self.assertIn("breathing", data2["answer"].lower())

    def test_predict_endpoint_resources(self):
        res = self.app.post('/predict',
                            data=json.dumps({"message": "I need mental health helpline numbers"}),
                            content_type='application/json')
        self.assertEqual(res.status_code, 200)
        data = json.loads(res.data)
        print("Resources response:", data["answer"])
        self.assertTrue(any(term in data["answer"].lower() for term in ["helpline", "hotline", "therapist", "resource", "14416", "988"]))


if __name__ == '__main__':
    unittest.main()
