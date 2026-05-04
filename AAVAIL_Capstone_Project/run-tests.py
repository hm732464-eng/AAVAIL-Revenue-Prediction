import unittest
import sys

if __name__ == "__main__":
    # اكتشاف كافة الاختبارات في مجلد unittests
    loader = unittest.TestLoader()
    suite = loader.discover('unittests', pattern='*tests.py')
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # الخروج بكود خطأ إذا فشلت الاختبارات لضمان جودة الـ CI/CD
    sys.exit(not result.wasSuccessful())