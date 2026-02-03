from django.contrib import admin
from .models import Vote, VoteStatistics


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('voter', 'target_type', 'get_target_name', 'vote_type', 'created_at')
    list_filter = ('target_type', 'vote_type', 'created_at')
    search_fields = ('voter__username', 'comment')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    
    def get_target_name(self, obj):
        if obj.target_type == 'trust_item' and obj.trust_item:
            return obj.trust_item.name
        elif obj.target_type == 'dimension' and obj.dimension:
            return obj.dimension.name
        return '-'
    get_target_name.short_description = '目标名称'


@admin.register(VoteStatistics)
class VoteStatisticsAdmin(admin.ModelAdmin):
    list_display = ('target_type', 'get_target_name', 'total_votes', 'approve_votes', 'question_votes', 'approve_rate', 'updated_at')
    list_filter = ('target_type', 'updated_at')
    ordering = ('-updated_at')
    readonly_fields = ('updated_at',)
    
    def get_target_name(self, obj):
        if obj.target_type == 'trust_item' and obj.trust_item:
            return obj.trust_item.name
        elif obj.target_type == 'dimension' and obj.dimension:
            return obj.dimension.name
        return '-'
    get_target_name.short_description = '目标名称'