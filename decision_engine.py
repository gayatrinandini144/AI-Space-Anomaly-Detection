def decision(temp, voltage, vibration):

    if voltage < 3:
        return "Reduce power usage"

    elif temp > 80:
        return "Activate cooling system"

    elif vibration > 0.15:
        return "Check mechanical subsystem"

    else:
        return "System Normal"


print(decision(100,2.8,0.1))