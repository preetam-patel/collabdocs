from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()

router.register(
    'workspaces',
    WorkspaceViewSet
)

router.register(
    'members',
    WorkspaceMemberViewSet
)

router.register(
    'documents',
    DocumentViewSet
)

router.register(
    'comments',
    CommentViewSet
)

router.register(
    'tags',
    TagViewSet
)

router.register(
    'auditlogs',
    AuditLogViewSet
)

urlpatterns = [
    path('', include(router.urls)),
]