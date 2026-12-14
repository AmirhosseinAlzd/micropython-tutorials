# Prints the log and simple statistics
temps = []
with open("weather.csv") as f:
    next(f)
    for line in f:
        parts = line.strip().split(",")
        if len(parts) == 3:
            temps.append(int(parts[1]))

if temps:
    print("samples:", len(temps))
    print("min %d  max %d  avg %.1f" % (min(temps), max(temps), sum(temps) / len(temps)))
