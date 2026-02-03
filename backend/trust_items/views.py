from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import TrustItem
from .serializers import TrustItemSerializer, TrustItemCreateSerializer


class TrustItemViewSet(viewsets.ModelViewSet):
    """信任度事项视图集"""
    queryset = TrustItem.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'creator']
    search_fields = ['name', 'description']
    ordering_fields = ['created_at', 'name']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action == 'create':
            return TrustItemCreateSerializer
        return TrustItemSerializer

    def get_queryset(self):
        queryset = TrustItem.objects.all()
        if self.request.query_params.get('my_items'):
            queryset = queryset.filter(creator=self.request.user)
        return queryset

    @action(detail=True, methods=['get'])
    def dimensions(self, request, pk=None):
        """获取事项的所有维度"""
        trust_item = self.get_object()
        dimensions = trust_item.dimensions.all()
        from dimensions.serializers import DimensionSerializer
        serializer = DimensionSerializer(dimensions, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def cases(self, request, pk=None):
        """获取事项的所有案例"""
        trust_item = self.get_object()
        cases = trust_item.cases.all()
        from cases.serializers import CaseSerializer
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)