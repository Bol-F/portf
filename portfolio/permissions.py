from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrDoctorOwner(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in ("admin", "doctor")
        )

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        if request.user.role == "admin":
            return True
        # doctor может менять только свои works
        return obj.doctor.user == request.user
