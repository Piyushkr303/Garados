class AuthorizationService:
    """Checks whether a user is allowed to act on a given resource."""

    def __init__(self, permissions=None):
        # permissions: dict of user_id -> set of resource_ids they may access
        self._permissions = permissions or {}

    def grant_access(self, user_id, resource_id):
        self._permissions.setdefault(user_id, set()).add(resource_id)

    def verify_access(self, user_id, resource_id):
        allowed = self._permissions.get(user_id, set())
        if resource_id not in allowed and "*" not in allowed:
            raise PermissionError(
                f"User {user_id} is not authorized to access resource {resource_id}"
            )
        return True
