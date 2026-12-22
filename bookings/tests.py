from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse

from .models import JobCard


class BookingFormTests(TestCase):
    def test_booking_form_is_public(self):
        response = self.client.get(reverse('booking_form'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Request an AC repair')

    def test_valid_submission_creates_job_card_without_customer_account(self):
        response = self.client.post(
            reverse('booking_form'),
            {
                'customer_name': 'Alex Customer',
                'phone': '555-0100',
                'email': '',
                'service_address': '10 Main Street',
                'ac_type': JobCard.ACType.SPLIT,
                'brand': 'Example',
                'issue_description': 'AC is not cooling',
                'preferred_date': '',
            },
        )

        self.assertRedirects(response, reverse('booking_submitted'))
        self.assertEqual(JobCard.objects.count(), 1)
        self.assertEqual(JobCard.objects.get().status, JobCard.Status.NEW)

    def test_invalid_submission_does_not_create_job_card(self):
        response = self.client.post(reverse('booking_form'), {})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(JobCard.objects.count(), 0)

    def test_job_cards_are_only_visible_in_admin_to_signed_in_staff(self):
        card = JobCard.objects.create(
            customer_name='Alex Customer',
            phone='+1 (555) 010-0200',
            service_address='10 Main Street',
            ac_type=JobCard.ACType.SPLIT,
            issue_description='AC is not cooling',
        )
        admin_url = reverse('admin:bookings_jobcard_changelist')

        response = self.client.get(admin_url)
        self.assertRedirects(response, f'{reverse("admin:login")}?next={admin_url}')

        technician = get_user_model().objects.create_user(
            username='technician',
            password='test-password',
            is_staff=True,
        )
        technician.user_permissions.add(
            Permission.objects.get(
                content_type__app_label='bookings',
                codename='view_jobcard',
            )
        )
        self.client.force_login(technician)

        response = self.client.get(admin_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, card.customer_name)
        self.assertContains(response, 'href="https://wa.me/15550100200"')
