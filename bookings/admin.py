from django.contrib import admin
from django.utils.html import format_html

from .models import JobCard


@admin.register(JobCard)
class JobCardAdmin(admin.ModelAdmin):
    list_display = (
        'customer_name',
        'phone',
        'whatsapp_link',
        'ac_type',
        'number_of_ac_units',
        'status',
        'created_at',
    )
    list_filter = ('status', 'ac_type', 'created_at')
    search_fields = ('customer_name', 'phone', 'email', 'service_address')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    fieldsets = (
        ('Customer', {
            'fields': ('customer_name', 'phone', 'email', 'service_address'),
        }),
        ('AC repair', {
            'fields': (
                'ac_type',
                'number_of_ac_units',
                'brand',
                'issue_description',
                'status',
                'created_at',
            ),
        }),
    )

    @admin.display(description='WhatsApp')
    def whatsapp_link(self, obj):
        phone_number = ''.join(character for character in obj.phone if character.isdigit())
        if not phone_number:
            return '-'
        return format_html(
            '<a href="https://wa.me/{}" target="_blank" rel="noopener noreferrer">Chat</a>',
            phone_number,
        )


admin.site.site_header = 'Admin'
admin.site.site_title = 'Admin'
admin.site.index_title = 'Job Cards'
