from auditlog.context import set_actor
from functools import wraps
from django.contrib.auth import get_user_model


def _get_actor(request):
        user = getattr(request, "user", None)
        if isinstance(user, get_user_model()) and user.is_authenticated:
            return user
        return None

def audit_request_method(f):
    @wraps(f)
    def wrapper(self, request, *args, **kwargs):
        with set_actor(_get_actor(request)):
             return f(self, request, *args, **kwargs)
        
    return wrapper

def audit_request_function(f):
    @wraps(f)
    def wrapper(request, *args, **kwargs):
        with set_actor(_get_actor(request)):
             return f(request, *args, **kwargs)
        
    return wrapper
        
