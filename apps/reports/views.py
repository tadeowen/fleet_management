from rest_framework import decorators, response, viewsets

from apps.permissions import RolePermission

from .models import Report
from .serializers import ReportSerializer


class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.select_related('generated_by')
    serializer_class = ReportSerializer
    permission_classes = [RolePermission]
    filterset_fields = ['report_type', 'file_format', 'generated_by']
    ordering_fields = ['created_at', 'report_type']

    def perform_create(self, serializer):
        serializer.save(generated_by=self.request.user)

    @decorators.action(detail=False, methods=['post'])
    def generate(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        report = serializer.save(generated_by=request.user, file_url='')
        return response.Response(self.get_serializer(report).data, status=201)
