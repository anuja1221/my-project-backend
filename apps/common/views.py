from rest_framework.response import Response
from rest_framework.decorators import api_view
def test_health(request):
    print("Response", request)
    return Response({'status': 'ok'})


@api_view(['GET']) # api_view is a decorator that allows us to define the HTTP methods that are allowed for the view
def check_health_auth(request):
    username = f"{request.user.first_name} {request.user.last_name}" if request.user.is_authenticated else "Anonymous"
    return Response({'status': 'ok', 'username': username})
