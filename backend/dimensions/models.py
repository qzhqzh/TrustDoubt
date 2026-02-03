from django.db import models
from django.contrib.auth import get_user_model
from trust_items.models import TrustItem
import uuid7

User = get_user_model()


class Dimension(models.Model):
    """评估维度"""
    id = models.UUIDField(primary_key=True, default=uuid7.uuid7, editable=False)
    trust_item = models.ForeignKey(TrustItem, on_delete=models.CASCADE, related_name='dimensions', verbose_name='所属事项')
    name = models.CharField(max_length=200, verbose_name='维度名称')
    description = models.TextField(verbose_name='维度描述')
    score = models.IntegerField(verbose_name='分值')
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='dimensions', verbose_name='创建者')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')
    is_validated = models.BooleanField(default=False, verbose_name='是否已验证有效')
    validation_rate = models.FloatField(default=0.0, verbose_name='验证率')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'dimensions'
        verbose_name = '评估维度'
        verbose_name_plural = '评估维度'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.trust_item.name} - {self.name}"

    def update_validation_rate(self):
        """更新验证率"""
        votes = self.votes.all()
        if not votes.exists():
            self.validation_rate = 0.0
        else:
            approve_votes = votes.filter(vote_type='approve').count()
            self.validation_rate = (approve_votes / votes.count()) * 100
        self.save(update_fields=['validation_rate'])

        # 如果验证率超过70%，标记为已验证
        if self.validation_rate >= 70:
            self.is_validated = True
        else:
            self.is_validated = False
        self.save(update_fields=['is_validated'])