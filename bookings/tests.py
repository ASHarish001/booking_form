from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse

from .models import JobCard


class BookingFormTests(TestCase):
    def test_booking_form_is_public(self):
        response = self.client.get(reverse('booking_form'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Request Service')

    def test_valid_submission_creates_job_card_without_customer_account(self):
        response = self.client.post(
            reverse('booking_form'),
            {
                'customer_name': 'Alex Customer',
                'phone': '555-0100',
                'email': '',
                'service_address': '10 Main Street',
                'ac_type': JobCard.ACType.SPLIT,
                'number_of_ac_units': '2',
                'brand': 'Example',
                'issue_description': '',
            },
            follow=True,
        )

        self.assertEqual(response.redirect_chain, [(reverse('booking_form'), 302)])
        self.assertContains(
            response,
            'Request successfully submitted. We will call for confirmation.',
        )
        self.assertEqual(JobCard.objects.count(), 1)
        job_card = JobCard.objects.get()
        self.assertEqual(job_card.status, JobCard.Status.NEW)
        self.assertEqual(job_card.number_of_ac_units, 2)
        self.assertEqual(job_card.issue_description, '')

    def test_form_does_not_offer_central_ac_or_preferred_date(self):
        response = self.client.get(reverse('booking_form'))
        form = response.context['form']

        self.assertNotIn('central', form.fields['ac_type'].choices)
        self.assertNotIn('preferred_date', form.fields)
        self.assertIn('number_of_ac_units', form.fields)

    def test_required_form_fields_are_marked_with_an_asterisk(self):
        response = self.client.get(reverse('booking_form'))
        form = response.context['form']
        required_count = sum(field.required for field in form.fields.values())

        self.assertEqual(
            response.content.count(b'class="required-marker"'),
            required_count,
        )

    def test_submission_rejects_central_ac_and_nonpositive_unit_count(self):
        response = self.client.post(
            reverse('booking_form'),
            {
                'customer_name': 'Alex Customer',
                'phone': '555-0100',
                'service_address': '10 Main Street',
                'ac_type': 'central',
                'number_of_ac_units': '0',
                'issue_description': 'AC is not cooling',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('ac_type', response.context['form'].errors)
        self.assertIn('number_of_ac_units', response.context['form'].errors)
        self.assertEqual(JobCard.objects.count(), 0)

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
