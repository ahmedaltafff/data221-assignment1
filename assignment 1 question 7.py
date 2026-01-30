def secondsToTime(seconds):

    if seconds < 0 or seconds >= 86400:
        return "invalid input"

    hours = seconds //3600
    remaining = seconds % 3600
    minutes = remaining //60
    secs = remaining % 60

    if hours <12:
        period = "AM"
    else:
        period = "PM"

    if hours == 0:
        hours = 12
    elif hours > 12:
        hours = hours - 12

    return str(hours) + " " + str(minutes) + " " + str(secs) + " " + period
print(secondsToTime(39067))