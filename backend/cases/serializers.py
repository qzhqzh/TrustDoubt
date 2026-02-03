from rest_framework import serializers
from .models import Case, CaseEvaluation
from authentication.serializers import UserSerializer
from trust_items.serializers import TrustItemSerializer
from dimensions.serializers import DimensionSerializer


class CaseEvaluationSerializer(serializers.ModelSerializer):
    """案例评估序列化器"""
    evaluator = UserSerializer(read_only=True)
    dimension_name = serializers.CharField(source='dimension.name', read_only=True)
    score = serializers.ReadOnlyField()

    class Meta:
        model = CaseEvaluation
        fields = ('id', 'case', 'dimension', 'dimension_name', 'is_compliant', 'notes',
                 'score', 'evaluator', 'created_at', 'updated_at')
        read_only_fields = ('id', 'evaluator', 'score', 'created_at', 'updated_at')

    def create(self, validated_data):
        validated_data['evaluator'] = self.context['request'].user
        return super().create(validated_data)


class CaseSerializer(serializers.ModelSerializer):
    """案例序列化器"""
    creator = UserSerializer(read_only=True)
    trust_item = TrustItemSerializer(read_only=True)
    evaluations = CaseEvaluationSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Case
        fields = ('id', 'trust_item', 'name', 'description', 'creator', 'total_score',
                 'is_trusted', 'status', 'status_display', 'evaluations', 'created_at', 'updated_at')
        read_only_fields = ('id', 'creator', 'total_score', 'is_trusted', 'created_at', 'updated_at')

    def create(self, validated_data):
        validated_data['creator'] = self.context['request'].user
        return super().create(validated_data)


class CaseCreateSerializer(serializers.ModelSerializer):
    """创建案例序列化器"""
    class Meta:
        model = Case
        fields = ('trust_item', 'name', 'description', 'status')


class CaseEvaluationBatchSerializer(serializers.Serializer):
    """批量评估序列化器"""
    evaluations = serializers.ListField(
        child=serializers.DictField(),
        min_length=1
    )

    def validate_evaluations(self, evaluations):
        required_fields = ['dimension', 'is_compliant']
        for i, evaluation in enumerate(evaluations):
            for field in required_fields:
                if field not in evaluation:
                    raise serializers.ValidationError(f"评估项 {i} 缺少必填字段: {field}")
        return evaluations