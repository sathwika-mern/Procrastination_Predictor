import csv
import random

# Number of rows you want
NUM_ROWS = 20000

# Open a new CSV file to write the data
with open('procrastination_data.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    
    # Write the header row
    writer.writerow(['work_completed_pct', 'attendance_pct', 'prev_completion_time_hrs', 'procrastination_risk_score'])
    
    # Generate 1000 lines of data
    for _ in range(NUM_ROWS):
        work_pct = random.randint(0, 100)
        attendance_pct = random.randint(30, 100) # Assuming most people attend at least 30%
        prev_time = round(random.uniform(1.0, 24.0), 1) # Hours spent on previous project
        
        # LOGIC: Calculate a realistic risk score based on inputs
        # Low work + Low attendance + High previous time = HIGH RISK
        risk = (100 - work_pct) * 0.45 + (100 - attendance_pct) * 0.35 + (prev_time / 24.0 * 100) * 0.20
        
        # Add a tiny bit of random "noise" so the ML model has to actually learn
        risk += random.uniform(-5, 5)
        
        # Make sure the score stays between 0 and 100
        risk = max(0, min(100, int(risk)))
        
        # Write the row to the CSV
        writer.writerow([work_pct, attendance_pct, prev_time, risk])

print(f"Successfully generated {NUM_ROWS} lines of data in 'procrastination_data.csv'!")