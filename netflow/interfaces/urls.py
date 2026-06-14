"""URL entry point for the netflow bounded context (interfaces layer).

This file aggregates every *delivery mechanism* for this context.
Django mounts this module from config/urls.py; individual adapters
(API, admin, etc.) define their own urlpatterns below.

Structure:
    config/urls.py                  project root (prefixes like /api/)
        └── netflow/interfaces/urls.py   bounded-context interfaces (this file)
                └── netflow/interfaces/api/urls.py   REST adapter

When you add a new interface (e.g. Django admin custom views), include it here:

    path("admin-tools/", include("netflow.interfaces.admin.urls")),
"""

from django.urls import include, path

urlpatterns = [
    # REST API — maps to /api/flows/ when mounted at /api/ in config/urls.py
    path("", include("netflow.interfaces.api.urls")),
]
