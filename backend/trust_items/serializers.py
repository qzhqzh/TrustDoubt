from rest_framework import serializers
from .models import TrustItem
from authentication.serializers import UserSerializer


class TrustItemSerializer(serializers.ModelSerializer):
    """信任度事项序列化器"""
    creator = UserSerializer(read_only=True)
    dimensions_count = serializers.ReadOnlyField()
    cases_count = serializers.ReadOnlyField()

    class Meta:
        model = TrustItem
        fields = ('id', 'name', 'description', 'creator', 'total_score', 'threshold_score',
                 'is_active', 'dimensions_count', 'cases_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'creator', 'created_at', 'updated_at')

    def create(self, validated_data):
        validated_data['creator'] = self.context['request'].user
        return super().create(validated_data)


class TrustItemCreateSerializer(serializers.ModelSerializer):
    """创建信任度事项序列化器"""
    class Meta:
        model = TrustItem
        fields = ('name', 'description', 'total_score', 'threshold_score', 'is_active')

    def validate(self, attrs):
        if attrs['threshold_score'] > attrs['total_score']:
            raise serializers.ValidationError("阈值分数不能超过总分")
        return attrs