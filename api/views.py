from django.shortcuts import render
import requests
import os
from dotenv import load_dotenv

load_dotenv()
def app(request):
    weather_data=None
    error_message=None
    if request.method == "POST":
        API_KEY = os.getenv("API_KEY")
        city=request.POST.get('city')
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
        response=requests.get(url)
        if response.status_code == 200 :
            data=response.json()
            weather_data={
                "city": city,
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "description": data["weather"][0]["description"],
            }
        else:
            error_message="City not found.please try again later"
    
    info={
        "weather_data":weather_data,
        "error_message":error_message,
    }
    return render(request,"api/climate.html",info)

# Create your views here.
