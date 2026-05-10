from rest_framework import serializers
from .models import (
    Workspace, WorkspaceMember, Document,
    DocumentVersion, Comment, Tag, AuditLog
)


class WorkspaceSerializer(serializers.ModelSerializer):
    member_count = serializers.SerializerMethodField()

    class Meta:
        model = Workspace
        fields = '__all__'

    def get_member_count(self, obj):
        return obj.workspacemember_set.count()

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Workspace name too short")
        return value


class WorkspaceMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkspaceMember
        fields = '__all__'


class DocumentSerializer(serializers.ModelSerializer):
    version_count = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = '__all__'

    def get_version_count(self, obj):
        return obj.versions.count()

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Title too short")
        return value


class DocumentVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentVersion
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'


class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = '__all__'