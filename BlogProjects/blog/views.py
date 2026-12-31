#import
import json
from django.http import JsonResponse
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from .serializers import RegistrationSerializer

#get data from body
def get_data(request):
    try:
        return json.loads(request.body)

    except:
        return {}

#get data from user
def get_user(request):
    auth = request.headers.get("Authorization")  # ram Token 1223hibjchdhcbhwhcvvhcvhvvcvcvvcvc
    if auth.startswith("Token "):
        key = auth.replace("Token ", "" , 1)    #  sbdsbsdbdvvhjvhjvhjvhcvh
        try:
            return Token.objects.get(key=key).user
        except Token.DoesNotExist:
            return None
    return None

#get register functions
@csrf_exempt
def get_register(request):
    serializer = RegistrationSerializer(data=get_data(request))
    if serializer.is_valid():
        user = serializer.save()    
        token = Token.objects.create(user=user)
        return JsonResponse({"token":token.key,"username":user.username},status=201)
    return JsonResponse({"error":serializer.errors},status=400)



@csrf_exempt
def get_login(request):
    data = get_data(request)
    user = authenticate(username=data.get("username"), password=data.get("password"))
    if user is None:
        return JsonResponse({"error": "Invalid credentials"}, status=401)

    token, created = Token.objects.get_or_create(user=user)
    return JsonResponse({"token": token.key})



# from blog.models import User
# user = User.objects.get(username="alkam")
#  user.set_password("alkam@123")
#  user.save()