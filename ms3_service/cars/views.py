from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Car

@api_view(['GET','POST'])
def cars(request):
    if request.method == 'GET':
        return Response(list(Car.objects.values()))
    Car.objects.create(**request.data)
    return Response(list(Car.objects.values()))

@api_view(['PUT'])
def car_update(request, id):
    Car.objects.filter(id=id).update(**request.data)
    return Response({'status':'updated'})

@api_view(['GET'])
def car_search(request):
    key = request.GET.get('keyword')
    qs = Car.objects.filter(carname__contains=key)
    return Response(list(qs.values()))
