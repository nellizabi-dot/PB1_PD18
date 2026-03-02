import unittest

from kalkulators import saskaitit


class TestKalkulators(unittest.TestCase):
    def test_saskaitit_pozitivi(self):
        self.assertEqual(saskaitit(2, 3), 5)

    def test_saskaitit_ar_nulli(self):
        self.assertEqual(saskaitit(10, 0), 10)

    def test_saskaitit_negativi(self):
        self.assertEqual(saskaitit(-2, -3), -5)

    def test_saskaitit_jaukti(self):
        self.assertEqual(saskaitit(-2, 5), 3)


if __name__ == "__main__":
    unittest.main()