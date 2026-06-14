"""Project-level URL configuration (Django ROOT_URLCONF).

Keep this file thin: only mount bounded contexts or global routes.
Business logic and views live in each app's interfaces/ layer.

Example URL tree for this project:

    /api/flows/                  FlowListView (list + search)
    /api/flows/top-talkers/      TopTalkersView

To add another bounded context later:

    path("billing/", include("billing.interfaces.urls")),
"""

from django.urls import include, path

urlpatterns = [
    path("api/", include("netflow.interfaces.urls")),
]
