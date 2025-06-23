import os
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
from channels.auth import AuthMiddlewareStack # For authentication later
import UpendoApp.routing # Import your app's routing (we'll create this next)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project_name.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(), # Handles standard HTTP requests
    "websocket": AuthMiddlewareStack( # Handles WebSocket requests
        URLRouter(
            UpendoApp.routing.websocket_urlpatterns # Your WebSocket URL patterns
        )
    ),
})