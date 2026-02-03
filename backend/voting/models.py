from django.db import models
from django.contrib.auth import get_user_model
from trust_items.models import TrustItem
from dimensions.models import Dimension
from cases.models import Case
import uuid7

User = get_user_model()


class Vote(models.Model):
    """投票模型"""
    VOTE_TYPES = [
        ('approve', '赞成'),
        ('question', '质疑'),
    ]
    
    TARGET_TYPES = [
        ('trust_item', '信任度事项'),
        ('dimension', '评估维度'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid7.uuid7, editable=False)
    voter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='votes', verbose_name='投票者')
    target_type = models.CharField(max_length=20, choices=TARGET_TYPES, verbose_name='投票目标类型')
    trust_item = models.ForeignKey(TrustItem, on_delete=models.CASCADE, related_name='votes', null=True, blank=True, verbose_name='事项')
    dimension = models.ForeignKey(Dimension, on_delete=models.CASCADE, related_name='votes', null=True, blank=True, verbose_name='维度')
    vote_type = models.CharField(max_length=20, choices=VOTE_TYPES, verbose_name='投票类型')
    comment = models.TextField(blank=True, verbose_name='评论')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='投票时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'votes'
        verbose_name = '投票'
        verbose_name_plural = '投票'
        unique_together = ['voter', 'target_type', 'trust_item', 'dimension']
        ordering = ['-created_at']

    def __str__(self):
        if self.target_type == 'trust_item':
            return f"{self.voter.username} 对事项 '{self.trust_item.name}' 的{self.get_vote_type_display()}票"
        else:
            return f"{self.voter.username} 对维度 '{self.dimension.name}' 的{self.get_vote_type_display()}票"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        
        # 如果是对维度的投票，更新维度的验证率
        if self.target_type == 'dimension' and self.dimension:
            self.dimension.update_validation_rate()


class VoteStatistics(models.Model):
    """投票统计"""
    id = models.UUIDField(primary_key=True, default=uuid7.uuid7, editable=False)
    target_type = models.CharField(max_length=20, choices=Vote.TARGET_TYPES, verbose_name='目标类型')
    trust_item = models.ForeignKey(TrustItem, on_delete=models.CASCADE, related_name='vote_stats', null=True, blank=True, verbose_name='事项')
    dimension = models.ForeignKey(Dimension, on_delete=models.CASCADE, related_name='vote_stats', null=True, blank=True, verbose_name='维度')
    total_votes = models.IntegerField(default=0, verbose_name='总投票数')
    approve_votes = models.IntegerField(default=0, verbose_name='赞成票数')
    question_votes = models.IntegerField(default=0, verbose_name='质疑票数')
    approve_rate = models.FloatField(default=0.0, verbose_name='赞成率')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'vote_statistics'
        verbose_name = '投票统计'
        verbose_name_plural = '投票统计'
        unique_together = ['target_type', 'trust_item', 'dimension']

    def __str__(self):
        if self.target_type == 'trust_item':
            return f"事项 '{self.trust_item.name}' 投票统计"
        else:
            return f"维度 '{self.dimension.name}' 投票统计"

    def update_statistics(self):
        """更新统计数据"""
        votes = Vote.objects.filter(
            target_type=self.target_type,
            trust_item=self.trust_item,
            dimension=self.dimension
        )
        
        self.total_votes = votes.count()
        self.approve_votes = votes.filter(vote_type='approve').count()
        self.question_votes = votes.filter(vote_type='question').count()
        
        if self.total_votes > 0:
            self.approve_rate = (self.approve_votes / self.total_votes) * 100
        else:
            self.approve_rate = 0.0
            
        self.save()