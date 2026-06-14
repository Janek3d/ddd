"""REST API routes for the netflow bounded context.

Views here should be thin adapters:
  HTTP request → parse input → call use case → serialize DTO → Response

Do NOT put domain logic or repository calls directly in urlpatterns.
Each path maps to a view class/function in views.py.

Mounted at: /api/  (via netflow/interfaces/urls.py → config/urls.py)

Example — adding a new endpoint:

    1. Create use case in netflow/application/use_cases/
    2. Add view in netflow/interfaces/api/views.py
    3. Register route here:

        path("flows/by-subnet/", FlowsBySubnetView.as_view(), name="flows-by-subnet"),

    4. Add serializer in serializers.py if the response shape is new
"""

from django.urls import path

from netflow.interfaces.api.views import FlowListView, TopTalkersView

urlpatterns = [
    # GET /api/flows/?src_ip=10.0.0.1&limit=100
    path("flows/", FlowListView.as_view(), name="flow-list"),
    # GET /api/flows/top-talkers/?limit=10
    path("flows/top-talkers/", TopTalkersView.as_view(), name="top-talkers"),
]
