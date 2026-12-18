import json
from math import floor
# Here we're separating name and hours, and return it via tuple
def parse_line(line):
    parts = line.strip().split(",")
    
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    hours_text = parts[-1].strip()
    
    if not hours_text.isdigit():
        raise ValueError("hours must be a whole number")
    hours_num = int(hours_text) 
    if hours_num < 1 or hours_num > 12:
        raise ValueError("hours must be from 1 to 12")
    row_entry = (name, hours_num)
    return row_entry
# Here we're divide each hour to 4 because after every 4 hours we give 1 free mail
def meals_earned(hours):
    return floor(hours / 4)

def load_totals(filename):
    try:
        with open(f"{filename}", 'r') as file:
            totals_map = json.load(file)
            return totals_map
    except FileNotFoundError:
        return {}
    
totals = load_totals("totals.json")
lines = []
found = True

try:
    with open("today.csv", 'r') as file:
        file.readline()
        lines = file.readlines()
except FileNotFoundError:
    print("File today.csv not found")
    found = False
# Here everything below runs only if today.csv exists  
if found:
    accepted = 0
    rejected = 0
    hours_today = 0
    errors = []
    line_number = 1
    for line in lines:
        line_number += 1
        if line.strip() == '':
            continue
        try:
            volunteer, hours = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
        else:
            totals[volunteer] = totals.get(volunteer, 0) + hours
            hours_today += hours
            accepted += 1
        
    with open("errors.txt", 'w') as file:
        for message in errors:
            file.write(message + '\n')
        
    with open("totals.json", 'w') as file:
        json.dump(totals, file, indent =2)
    
    with open("history.txt", 'a') as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {hours_today} hours\n")
    
    print(f"Accepted shifts: {accepted}")
    print(f"Rejected shifts: {rejected}")
    print(f"Hours today: {hours_today}")
    print(f"Free meals earned: {meals_earned(hours_today)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, hours in totals.items():
            print(f"  {name}: {hours}")
        top_name = None
        top_hours = -1
        for name, hours in totals.items():
            if hours > top_hours:  
                top_name = name
                top_hours = hours
        print(f"Top volunteer: {top_name} ({top_hours} hours)")
        
#This code was written by FMCO-04 group student ---- Shakirov Boburbek ----