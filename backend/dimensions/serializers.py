from rest_framework import serializers
from .models import Dimension
from authentication.serializers import UserSerializer


class DimensionSerializer(serializers.ModelSerializer):
    """维度序列化器"""
    creator = UserSerializer(read_only=True)
    trust_item_name = serializers.CharField(source='trust_item.name', read_only=True)

    class Meta:
        model = Dimension
        fields = ('id', 'trust_item', 'trust_item_name', 'name', 'description', 'score',
                 'creator', 'is_active', 'is_validated', 'validation_rate', 'created_at', 'updated_at')
        read_only_fields = ('id', 'creator', 'created_at', 'updated_at', 'validation_rate', 'is_validated')

    def create(self, validated_data):
        validated_data['creator'] = self.context['request'].user
        return super().create(validated_data)

    def validate(self, attrs):
        trust_item = attrs['trust_item']
        score = attrs['score']
        
        # 检查该事项的所有维度总分是否超过事项总分
        existing_dimensions = trust_item.dimensions.exclude(id=self.instance.id if self.instance else None)
        total_existing_score = sum(dim.score for dim in existing_dimensions)
        
        if total_existing_score + score > trust_item.total_score:
            raise serializers.ValidationError(
                f"所有维度总分不能超过事项总分 {trust_item.total_score}，当前已分配 {total_existing_score}"
            )
        
        return attrs


class DimensionCreateSerializer(serializers.ModelSerializer):
    """创建维度序列化器"""
    class Meta:
        model = Dimension
        fields = ('trust_item', 'name', 'description', 'score', 'is_active')