from django.core.validators import MinValueValidator
from django.db import models


class JobCard(models.Model):
    class ACType(models.TextChoices):
        SPLIT = 'split', 'Split AC'
        WINDOW = 'window', 'Window AC'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        NEW = 'new', 'New'
        SCHEDULED = 'scheduled', 'Scheduled'
        IN_PROGRESS = 'in_progress', 'In progress'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    service_address = models.TextField()
    ac_type = models.CharField(max_length=20, choices=ACType.choices)
    number_of_ac_units = models.PositiveIntegerField(
        'Number of AC units',
        default=1,
        validators=[MinValueValidator(1)],
    )
    brand = models.CharField(max_length=80, blank=True)
    issue_description = models.TextField(blank=True)
    preferred_date = models.DateField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Job Card'
        verbose_name_plural = 'Job Cards'

    def __str__(self):
        return f'{self.customer_name} - {self.get_ac_type_display()}'
