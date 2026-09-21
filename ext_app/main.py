from datetime import datetime

from fastapi import FastAPI

app = FastAPI(title="tellHowToGreet")

@app.get("/tell-greet")
def tell_greet():

    greeting = ""

    #config date and time now
    dt = datetime
    time_now = dt.now()

    #get the time data
    time_data = str(time_now).split(' ')[1]

    #get hour data
    hour = str(time_data).split(':')[0]

    #check the time range to tell the correct greetings
    if int(hour) >= 0 and int(hour) <= 11:
        greeting = "Good Morning"

    elif int(hour) >= 12 and int(hour) <= 4:
        greeting = "Good Afternoon"
    
    elif int(hour) >= 5 and int(hour) <= 23:
        greeting = "Good Evening"

    else:
        greeting = ""
    
    return {
        "greeting": f"{greeting}"
    }

