from time import ctime

import requests
import random
import os
from datetime import date
from datetime import time
import calendar


def getWeather():
    global responseAsJSON
    APIfile=open("./.venv/APIkeyDoc","r")
    APIkey=APIfile.readline()
    response=requests.get("https://data.hub.api.metoffice.gov.uk/sitespecific/v0/point/hourly?excludeParamterMetadata=true&includeLocationName=true&latitude=53.788123&longitude=-1.528409",headers = {
        "ApiKey": APIkey})
    #print(response.status_code)
    responseAsJSON=response.json()
    #print(responseAsJSON['features'][0]['properties']['modelRunDate'])
    #print(responseAsJSON['features'][0]['properties']['timeSeries'][0])
    #print(responseAsJSON['features'][0]['properties']['timeSeries'][0]['screenTemperature'])
    return responseAsJSON

#getWeather()

def RandomMessage(messageType):
    messageDict={"BasicGreetings":0,"windMSGnot":10,"windMSGslight":20,"wingMSGwindy":30,"windMSGvery":40,"windMSGBad":50,
                 "tempMSGfreezing":60,"tempMSGunder5":70,"tempMSGunder10":80,"tempMSGunder15":90,"tempMSGunder20":100,"tempMSGunder25":110,
                 "rainMSGdry":120,"rainMSGunder20":120,"rainMSGunder40":130,"rainMSGunder50":140,"rainMSGunder75":150,"rainMSGunder100":160,
                 }
    lowerbound=messageDict[messageType]+1
    upperbound=messageDict[messageType]+9
    SelectedMessage=random.randint(lowerbound,upperbound)
    FileMethod=open("C:/Users/peter/PycharmProjects/MetOfficeAPIstuff/Messages",'r')
    lineCounter=0
    while lineCounter<SelectedMessage:
        text=FileMethod.readline()
        lineCounter+=1
    print(text)

def getMessageWind():
    responseAsJSON=getWeather()
    if float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['windGustSpeed10m']) < 0.00:
        RandomMessage("windMSGnot")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['windGustSpeed10m']) < 5.00:
        RandomMessage("windMSGslight")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['windGustSpeed10m']) < 10.00:
        RandomMessage("windMSGwindy")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['windGustSpeed10m']) < 20.00:
        RandomMessage("windMSGvery")
    else:
        RandomMessage("windMSGBad")

def getMessageTemp():
    responseAsJSON = getWeather()
    if float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['screenTemperature']) < 0.00:
        RandomMessage("tempMSGfreezing")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['screenTemperature']) < 5.00:
        RandomMessage("tempMSGunder5")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['screenTemperature']) < 10.00:
        RandomMessage("tempMSGunder10")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['screenTemperature']) < 15.00:
        RandomMessage("tempMSGunder15")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['screenTemperature']) < 20.00:
        RandomMessage("tempMSGunder20")
    else:
        RandomMessage("tempMSGunder25")

def getMessageRain():
    responseAsJSON = getWeather()
    if float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['probOfPrecipitation']) < 0.00:
        RandomMessage("rainMSGdry")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['probOfPrecipitation']) < 20.00:
        RandomMessage("rainMSGunder20")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['probOfPrecipitation']) < 40.00:
        RandomMessage("rainMSGunder40")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['probOfPrecipitation']) < 50.00:
        RandomMessage("rainMSGunder50")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['probOfPrecipitation']) < 75.00:
        RandomMessage("rainMSGunder75")
    elif float(responseAsJSON['features'][0]['properties']['timeSeries'][0]['probOfPrecipitation']) < 100.00:
        RandomMessage("rainMSGunder100")


#print(date.today())
todaysdate=date.today()
dateAsList=todaysdate.strftime("%Y.%m.%d")
dateAsList=dateAsList.split(".")
#print(dateAsList)
today=calendar.weekday(int(dateAsList[0]),int(dateAsList[1]),int(dateAsList[2]))
daysOFweek={0:"Monday",1:"Tuesday",2:"Wednesday",3:"Thursday",4:"Friday",5:"Saturday",6:"Sunday"}
months={1:"January",2:"Febuary",3:"March",4:"April",5:"May",6:"June",7:"July",8:"August",9:"September",10:"October",11:"November",12:"December"}

#print(str(daysOFweek[today])+", "+str(int(dateAsList[2]))+", "+str(months[int(dateAsList[1])]))

def specificTime():
    currentTime = ctime()
    currentTimeList = currentTime.split(" ")
    return currentTimeList[3]

def averageTime():
    timeRightNow = str(specificTime())[0:5]
    return timeRightNow


def getEnding():
    if str(int(dateAsList[2]))[-1] == "1":
        ending="st"
        if int(dateAsList[2]) == 11:
            ending="th"
    elif str(int(dateAsList[2]))[-1] == "2":
        ending="nd"
        if int(dateAsList[2]) == 12:
            ending="th"
    elif str(int(dateAsList[2]))[-1] == "3":
        ending="rd"
        if int(dateAsList[2]) == 13:
            ending="th"
    elif str(int(dateAsList[2]))[-1]=="0":
        ending="th"
    return ending


def giveMeFullMoment():
    print("It is",averageTime(),"on",daysOFweek[today],str(int(dateAsList[2]))+str(getEnding())+" of "+str(months[int(dateAsList[1])]))

#giveMeFullMoment()
print(specificTime())
getMessageWind()
getMessageRain()
getMessageTemp()