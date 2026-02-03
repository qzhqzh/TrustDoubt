from rest_framework import serializers
from .models import Vote, VoteStatistics
from authentication.serializers import UserSerializer


class VoteSerializer(serializers.ModelSerializer):
    """投票序列化器"""
    voter = UserSerializer(read_only=True)
    vote_type_display = serializers.CharField(source='get_vote_type_display', read_only=True)
    target_type_display = serializers.CharField(source='get_target_type_display', read_only=True)
    
    # 添加目标名称字段
    target_name = serializers.SerializerMethodField()

    class Meta:
        model = Vote
        fields = ('id', 'voter', 'target_type', 'target_type_display', 'trust_item', 'dimension',
                 'target_name', 'vote_type', 'vote_type_display', 'comment', 'created_at', 'updated_at')
        read_only_fields = ('id', 'voter', 'created_at', 'updated_at')

    def get_target_name(self, obj):
        if obj.target_type == 'trust_item' and obj.trust_item:
            return obj.trust_item.name
        elif obj.target_type == 'dimension' and obj.dimension:
            return obj.dimension.name
        return None

    def create(self, validated_data):
        validated_data['voter'] = self.context['request'].user
        return super().create(validated_data)

    def validate(self, attrs):
        target_type = attrs.get('target_type')
        trust_item = attrs.get('trust_item')
        dimension = attrs.get('dimension')

        if target_type == 'trust_item' and not trust_item:
            raise serializers.ValidationError("对事项投票时必须指定事项")
        
        if target_type == 'dimension' and not dimension:
            raise serializers.ValidationError("对维度投票时必须指定维度")
        
        # 确保不能同时对事项和维度投票
        if target_type == 'trust_item' and dimension:
            raise serializers.ValidationError("对事项投票时不能指定维度")
        
        if target_type == 'dimension' and trust_item:
            raise serializers.ValidationError("对维度投票时不能指定事项")
        
        return attrs


class VoteCreateSerializer(serializers.ModelSerializer):
    """创建投票序列化器"""
    class Meta:
        model = Vote
        fields = ('target_type', 'trust_item', 'dimension', 'vote_type', 'comment')


class VoteStatisticsSerializer(serializers.ModelSerializer):
    """投票统计序列化器"""
    target_name = serializers.SerializerMethodField()
    target_type_display = serializers.CharField(source='get_target_type_display', read_only=True)

    class Meta:
        model = VoteStatistics
        fields = ('id', 'target_type', 'target_type_display', 'trust_item', 'dimension',
                 'target_name', 'total_votes', 'approve_votes', 'question_votes', 
                 'approve_rate', 'updated_at')
        read_only_fields = ('id', 'updated_at')

    def get_target_name(self, obj):
        if obj.target_type == 'trust_item' and obj.trust_item:
            return obj.trust_item.name
        elif obj.target_type == 'dimension' and obj.dimension:
            return obj.dimension.name
        return None