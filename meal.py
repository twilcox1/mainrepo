def main():
    time = input("input time in HH:MM format ")
    time_in_hours = convert(time)
    if time_in_hours >= 7.0 and time_in_hours < 8.0:
        print("breakfast time")
    elif time_in_hours >= 18 and time_in_hours < 19:
        print("dinner time")
    elif time_in_hours >= 12 and time_in_hours < 13:
        print("lunch time")
    else:
        return

def convert(time):
    hours, minutes = time.split(":")
    hours = int(hours)
    minutes = int(minutes)
    return hours

main()




