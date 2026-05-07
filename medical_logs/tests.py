from datetime import date, datetime, time
from types import SimpleNamespace

from django.test import SimpleTestCase, override_settings
from django.utils import timezone

from .tasks import _due_dose_times, _reminder_was_already_sent


@override_settings(TIME_ZONE='Asia/Amman', USE_TZ=True)
class MedicationReminderScheduleTests(SimpleTestCase):
    def aware(self, year, month, day, hour, minute):
        value = datetime(year, month, day, hour, minute)
        return timezone.make_aware(value, timezone.get_current_timezone())

    def medication(self, **overrides):
        data = {
            'frequency_per_day': 3,
            'first_dose_time': time(22, 42),
            'start_date': date(2026, 5, 7),
            'end_date': date(2026, 5, 12),
            'last_reminder_sent_for': None,
        }
        data.update(overrides)
        return SimpleNamespace(**data)

    def test_due_dose_is_not_missed_between_beat_runs(self):
        med = self.medication()
        now = self.aware(2026, 5, 7, 22, 45)

        self.assertEqual(
            _due_dose_times(med, now),
            [self.aware(2026, 5, 7, 22, 42)],
        )

    def test_schedule_does_not_create_same_day_doses_before_first_dose(self):
        med = self.medication()
        now = self.aware(2026, 5, 7, 14, 40)

        self.assertEqual(_due_dose_times(med, now), [])

    def test_sent_dose_is_detected_as_duplicate(self):
        sent_for = self.aware(2026, 5, 7, 22, 42)
        med = self.medication(last_reminder_sent_for=sent_for)

        self.assertTrue(_reminder_was_already_sent(med, sent_for))
