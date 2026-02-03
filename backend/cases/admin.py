from django.contrib import admin
from .models import Case, CaseEvaluation


class CaseEvaluationInline(admin.TabularInline):
    model = CaseEvaluation
    extra = 0
    readonly_fields = ('score', 'created_at', 'updated_at')


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ('name', 'trust_item', 'creator', 'status', 'total_score', 'is_trusted', 'created_at')
    list_filter = ('status', 'is_trusted', 'trust_item', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('total_score', 'is_trusted', 'created_at', 'updated_at')
    inlines = [CaseEvaluationInline]
    
    fieldsets = (
        ('基本信息', {
            'fields': ('trust_item', 'name', 'description', 'creator')
        }),
        ('状态', {
            'fields': ('status',)
        }),
        ('评分结果', {
            'fields': ('total_score', 'is_trusted'),
            'description': '系统自动计算，不可手动修改'
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(CaseEvaluation)
class CaseEvaluationAdmin(admin.ModelAdmin):
    list_display = ('case', 'dimension', 'is_compliant', 'score', 'evaluator', 'created_at')
    list_filter = ('is_compliant', 'dimension', 'evaluator', 'created_at')
    search_fields = ('case__name', 'dimension__name', 'notes')
    ordering = ('-created_at',)
    readonly_fields = ('score', 'created_at', 'updated_at')