from django.contrib import admin
from .models import TrustItem


@admin.register(TrustItem)
class TrustItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'creator', 'total_score', 'threshold_score', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'description', 'creator')
        }),
        ('评分设置', {
            'fields': ('total_score', 'threshold_score')
        }),
        ('状态', {
            'fields': ('is_active',)
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )