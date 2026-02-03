from django.contrib import admin
from .models import Dimension


@admin.register(Dimension)
class DimensionAdmin(admin.ModelAdmin):
    list_display = ('name', 'trust_item', 'score', 'is_active', 'is_validated', 'validation_rate', 'created_at')
    list_filter = ('is_active', 'is_validated', 'trust_item', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at', 'validation_rate')
    
    fieldsets = (
        ('基本信息', {
            'fields': ('trust_item', 'name', 'description', 'creator')
        }),
        ('评分设置', {
            'fields': ('score',)
        }),
        ('验证状态', {
            'fields': ('is_active', 'is_validated', 'validation_rate')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )