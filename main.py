import requests
from datetime import datetime, timezone
import smtplib

MY_LAT = 21.916222 # Your latitude
MY_LONG = 95.955971 # Your longitude

MY_EMAIL = "sunandarwin20220925@gmail.com"
PASSWORD = "ifcu drur jxsw ufya"

response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

#Your position is within +5 or -5 degrees of the ISS position.

def iss_is_close():

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    # Within +5 or -5 degrees of my position
    return(
        MY_LAT -5 <= iss_latitude <= MY_LAT + 5
        and MY_LONG -5 <= iss_longitude <= MY_LONG + 5
    )

def is_dark():

    parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now(timezone.utc).hour
    return time_now >= sunrise and time_now <= sunset



#If the ISS is close to my current position
if not iss_is_close() or not is_dark():
# and it is currently dark
# Then send me an email to tell me to look up.
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject: Sunrise and Sunset is close!\n\n Look up the sky",
        )
# BONUS: run the code every 60 seconds.



