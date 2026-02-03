from django.db import models
from django.contrib.auth import get_user_model
from trust_items.models import TrustItem
from dimensions.models import Dimension
import uuid7

User = get_user_model()


class Case(models.Model):
    """评估案例"""
    id = models.UUIDField(primary_key=True, default=uuid7.uuid7, editable=False)
    trust_item = models.ForeignKey(TrustItem, on_delete=models.CASCADE, related_name='cases', verbose_name='所属事项')
    name = models.CharField(max_length=200, verbose_name='案例名称')
    description = models.TextField(verbose_name='案例描述')
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cases', verbose_name='创建者')
    total_score = models.IntegerField(default=0, verbose_name='总得分')
    is_trusted = models.BooleanField(default=False, verbose_name='是否可信')
    status = models.CharField(
        max_length=20,
        choices=[
            ('draft', '草稿'),
            ('in_progress', '进行中'),
            ('completed', '已完成'),
        ],
        default='draft',
        verbose_name='状态'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'cases'
        verbose_name = '评估案例'
        verbose_name_plural = '评估案例'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def calculate_total_score(self):
        """计算总分"""
        evaluations = self.evaluations.all()
        total = sum(eval.score for eval in evaluations if eval.is_compliant)
        self.total_score = total
        
        # 判断是否可信
        threshold = self.trust_item.threshold_score
        self.is_trusted = total >= threshold
        
        self.save(update_fields=['total_score', 'is_trusted'])
        return total


class CaseEvaluation(models.Model):
    """案例维度评估"""
    id = models.UUIDField(primary_key=True, default=uuid7.uuid7, editable=False)
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name='evaluations', verbose_name='所属案例')
    dimension = models.ForeignKey(Dimension, on_delete=models.CASCADE, related_name='evaluations', verbose_name='评估维度')
    is_compliant = models.BooleanField(default=False, verbose_name='是否符合')
    notes = models.TextField(blank=True, verbose_name='评估说明')
    evaluator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='evaluations', verbose_name='评估者')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'case_evaluations'
        verbose_name = '案例评估'
        verbose_name_plural = '案例评估'
        unique_together = ['case', 'dimension']
        ordering = ['dimension__name']

    def __str__(self):
        return f"{self.case.name} - {self.dimension.name}"

    @property
    def score(self):
        """获取该维度的分值"""
        return self.dimension.score if self.is_compliant else 0

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # 重新计算案例总分
        self.case.calculate_total_score()