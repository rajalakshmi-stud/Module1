traffic_fraction = float(input())
if traffic_fraction>0.5:
    print("High Traffic!")
elif traffic_fraction > 0.25 and traffic_fraction<=0.5:
    print("Medium Traffic")
else:
    print("Low Traffic")