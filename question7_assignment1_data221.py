import math      #Math module to gain access to floor function
given_seconds =77899

#Using the floor function to round down and get the nearest whole number
hours = math.floor(given_seconds/3600)
minutes = math.floor((given_seconds-(3600*hours))/60)
seconds = (given_seconds-(3600*hours)) - (60*minutes)
if given_seconds < 43200:
    time = "AM"
else:
    time = "PM"
    hours -= 12

print(hours, minutes,seconds, time)