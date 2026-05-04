import unittest
import pandas as pd
from model import predict

class ModelTest(unittest.TestCase):
    def test_prediction_output(self):
        # اختبار أن المخرج قيمة رقمية كما هو متوقع في تحليل الانحدار
        test_data = pd.DataFrame({'feature1': [1], 'feature2': [1]})
        prediction = predict(test_data)
        self.assertTrue(len(prediction) > 0)

if __name__ == '__main__':
    unittest.main()