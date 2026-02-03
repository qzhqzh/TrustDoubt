from django.db import models
from django.contrib.auth import get_user_model
import uuid7

User = get_user_model()


class TrustItem(models.Model):
    """信任度排查事项"""
    id = models.UUIDField(primary_key=True, default=uuid7.uuid7, editable=False)
    name = models.CharField(max_length=200, verbose_name='事项名称')
    description = models.TextField(verbose_name='事项描述')
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='trust_items', verbose_name='创建者')
    total_score = models.IntegerField(default=100, verbose_name='总分')
    threshold_score = models.IntegerField(default=60, verbose_name='可信阈值分数')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'trust_items'
        verbose_name = '信任度事项'
        verbose_name_plural = '信任度事项'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    @property
    def dimensions_count(self):
        """维度数量"""
        return self.dimensions.count()

    @property
    def cases_count(self):
        """案例数量"""
        return self.cases.count()