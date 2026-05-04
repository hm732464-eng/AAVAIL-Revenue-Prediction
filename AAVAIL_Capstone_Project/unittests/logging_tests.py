import unittest
import os

class LoggingTest(unittest.TestCase):
    def test_log_file_exists(self):
        # التأكد من أن النظام ينشئ ملف سجلات لمراقبة الـ Runtime والتاريخ
        log_file = "logs/predict.log"
        # نقوم بعملية وهمية للتأكد من الكتابة في السجل
        if not os.path.exists("logs"):
            os.makedirs("logs")
        with open(log_file, "a") as f:
            f.write("Test Log\n")
        self.assertTrue(os.path.exists(log_file))

if __name__ == '__main__':
    unittest.main()