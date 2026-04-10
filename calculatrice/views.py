from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

def home(request):

    return render(request, 'index.html')

class Addition(APIView):

    def post(self, request):
        nbr1 = request.data.get('nbr1')
        nbr2 = request.data.get('nbr2')

        if nbr1 is None or nbr2 is None:
            return Response(
                {'erreur': 'le nombre 1 et 2 sont obligatoire'},
                status=status.HTTP_400_BAD_REQUEST
                )
        resultat = float(nbr1) + float(nbr2)

        return Response(
                {'operation ':'adtion',
                 'nbr 1':'nbr1',
                 'nbr 2':'nbr2',
                 'resultat':resultat
                },
                status=status.HTTP_200_OK)
