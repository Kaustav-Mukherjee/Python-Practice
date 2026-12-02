event_name = input("Enter the name of the event/occasion: ")
cost = float(input("Enter the cost of the event/occasion: "))
service_charge = float(input("Was there a tip or a service charge? Enter a whole number (e.g., 15 for 15%): ").strip("%"))
service_charge_total = (service_charge/100)*cost
group_size = int(input("Enter the group size: "))
grand_total = cost + service_charge_total
total_per_person = grand_total/group_size

output = f"""
Welcome to PayUp !

Here's the breakdown for {event_name}:

Cost: ${cost}
Service Charge: ${service_charge_total}
Group Size: {group_size}
Grand Total: ${grand_total}

Each person must PayUp: ${total_per_person:.2f}
"""
#to format the float to 2 decimal places, we use :.2f in the f-string

print(output)