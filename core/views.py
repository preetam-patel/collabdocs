from django.db import transaction, IntegrityError
from django.db.models import Q, Count
from rest_framework import status
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action

from .models import *
from .serializers import *


class WorkspaceViewSet(ModelViewSet):
    queryset = Workspace.objects.all()
    serializer_class = WorkspaceSerializer

    def perform_create(self, serializer):
        with transaction.atomic():
            workspace = serializer.save()

            try:
                WorkspaceMember.objects.create(
                    workspace=workspace,
                    user=workspace.owner,
                    role='admin'
                )
            except IntegrityError:
                pass

    @action(detail=True, methods=['get'])
    def stats(self, request, pk=None):
        workspace = self.get_object()

        doc_count = workspace.documents.count()

        return Response({
            "workspace": workspace.name,
            "documents": doc_count
        })


class WorkspaceMemberViewSet(ModelViewSet):
    queryset = WorkspaceMember.objects.all()
    serializer_class = WorkspaceMemberSerializer

    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except IntegrityError:
            return Response(
                {"message": "Member already exists"},
                status=409
            )


class DocumentViewSet(ModelViewSet):
    queryset = Document.objects.select_related(
        'workspace',
        'created_by'
    )

    serializer_class = DocumentSerializer

    def perform_create(self, serializer):
        with transaction.atomic():
            doc = serializer.save()

            DocumentVersion.objects.create(
                document=doc,
                version_number=doc.versions.count() + 1,
                content_snapshot=doc.content
            )

    def perform_update(self, serializer):
        with transaction.atomic():
            doc = serializer.save()

            DocumentVersion.objects.create(
                document=doc,
                version_number=doc.versions.count() + 1,
                content_snapshot=doc.content
            )

    def get_queryset(self):
        queryset = super().get_queryset()

        q = self.request.query_params.get('search')

        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) |
                Q(content__icontains=q)
            )

        return queryset

    @action(detail=True, methods=['get'])
    def versions(self, request, pk=None):
        doc = self.get_object()

        versions = doc.versions.all()

        serializer = DocumentVersionSerializer(
            versions,
            many=True
        )

        return Response(serializer.data)


class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


class TagViewSet(ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class AuditLogViewSet(ModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer