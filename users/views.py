import json
from django.http import JsonResponse
from django.shortcuts import render
from .models import Users
from .serializers import UserSerializer
from django.views.decorators.csrf import csrf_exempt 




# Create your views here.
def  home_page(request):
    return JsonResponse({'status':'200k'})

# for event organizers

def get_user(request,input_id):
    u1 = Users.objects.get(id=input_id)
    # print(u1.name)
    # user_dict={}
    # user_dict['name']=u1.name
    # user_dict['role']=u1.role
    return JsonResponse({
        'user_details': UserSerializer(u1).data
    })

@csrf_exempt
def create_users(request):
    if request.method !='POST':
        return JsonResponse({'detail':'method not allowed'})
    
    data = json.loads(request.body)
    # object userserializer
    sr = UserSerializer(data = data)
    if sr.is_valid():
        Users = sr.save()
        return JsonResponse(UserSerializer(Users).data,)
    
    return JsonResponse(sr.errors)

# read one get coloumn from database
def get_user1(request):
    ue1 = Users.objects.all()
    return JsonResponse(UserSerializer(ue1, many = True).data, safe=False)


# def updated_user(request,input_id1):

@csrf_exempt
def updated_user(request,input_id):
    user = Users.objects.get(id=input_id)
    data = json.loads(request.body)
    partial = request.method =='PATCH'
    sr = UserSerializer(user,data = data,partial = partial)
    if sr.is_valid():
        user = sr.save()
        return JsonResponse(UserSerializer(user).data)
    return JsonResponse(sr.errors)






# for feedback system


@csrf_exempt
def create_users(request):
    if request.method !='POST':
        return JsonResponse({'detail':'method not allowed'})
    
    data = json.loads(request.body)
    # object userserializer
    sr = UserSerializer(data = data)
    if sr.is_valid():
        Users = sr.save()
        return JsonResponse(UserSerializer(Users).data,)
    
    return JsonResponse(sr.errors)