from datetime import date

from django.test import SimpleTestCase

from .views import normalize_date


class NormalizeDateTests(SimpleTestCase):
    def test_iso_format_is_accepted(self):
        self.assertEqual(normalize_date('2024-07-05'), date(2024, 7, 5))

    def test_slash_format_is_accepted(self):
        self.assertEqual(normalize_date('05/07/2024'), date(2024, 7, 5))

    def test_invalid_value_returns_none(self):
        self.assertIsNone(normalize_date('not-a-date'))
