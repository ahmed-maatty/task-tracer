from django.http import JsonResponse ## <-- return json response
from .models import Task ## <-- this for importing the database model
from django.views.decorators.http import require_http_methods ## <-- this for import decorator specify the http method that allowed to use it with this api
from django.views.decorators.csrf import csrf_exempt ## <-- this for asking for requiring sessions for the methods
from django.forms.models import model_to_dict ## <-- convert editable fields from django model to python dictionary (required for put and patch) 
import json ## <-- making python able to handle json files

## JSONDecodeError this is the error that json will return it when it happens 
@require_http_methods(['GET'])
def getAllTasks(request):
    try:
        Tasks = list(Task.objects.values('description' , 'status'))
        if not Tasks : 
            return JsonResponse({"message" : "No Tasks Found!"} , status = 404)
        return JsonResponse({"Tasks" : Tasks }  , status = 200)
    except json.JSONDecodeError as error :
        print(error)
        return JsonResponse({"message" : "Internal Server Error!"} , status=500)