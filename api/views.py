from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def check_age(request):
    data = request.data
    name = data.get('name', '').strip()
    try:
        age = int(data.get('age', 0))
    except Exception:
        return Response({"ok": False, "message": "Invalid age value"}, status=status.HTTP_400_BAD_REQUEST)

    gender = data.get('gender', 'male').lower()
    if gender not in ('male', 'female'):
        return Response({"ok": False, "message": "Gender must be 'male' or 'female'."}, status=status.HTTP_400_BAD_REQUEST)
    
     
    
    if age <= 5:
        return Response({
            "message": f"{name}, Bokacoda natok korish, Ai boyoshay biyar kotha cinta korcish..! "
        })
    

    required = 21 if gender == 'male' else 18
    if age >= required:
        return Response({"ok": True, "eligible": True, "message": f"{name or 'User'}, Abar biya kor are koto din single takby {age} years hoya gacy..! "})
    
   

    else:
        wait = required - age
        return Response({"ok": True, "eligible": False, "message": f"{name or 'User'},Tor akono {wait} Years wait korty hoby, oto basto kn biya korar jonno ❌"}, status=status.HTTP_200_OK)
 