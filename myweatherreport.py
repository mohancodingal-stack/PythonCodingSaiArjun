import datetime 
import calendar
city=input("City name please.")
temp=float(input("Temperature outside in C"))
if temp > 25:
    print("Great Day to go outside!")
else:
    print("Grab a jacket before u step out")
if temp >35 :
    print("scorching hot")
elif temp >25:
    print("warm and sunny")
elif temp >15:
    print("cool and breezy")
else:
    print("Freezing cold")
city=input("City name please.")
time=datetime.datetime.now()
print(time)
print(calendar.calendar(time.year))


#Step 6: Import datetime and calendar. Use datetime.datetime.now() to get the current date and time. Print the city name and the time. Then use calendar.calendar(now.year) to print the full year calendar."""