import csv, random, os
random.seed(42)
os.makedirs('data/sample', exist_ok=True)
companies=[('Flash Cab',19600),('Taxi Affiliation',12000),('Medallion',9000)]
with open('data/sample/project_sql_result_01.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['company_name','trips_amount']); w.writerows(companies)
with open('data/sample/project_sql_result_04.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['dropoff_location_name','average_trips']); w.writerows([('Loop',1200),("O'Hare",900),('River North',800)])
with open('data/sample/project_sql_result_07.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['start_ts','weather_conditions','duration_seconds'])
 for i in range(200):
  rain=i%2==0
  w.writerow([f'2017-11-25 {i%24:02d}:00:00','Bad' if rain else 'Good', random.randint(2400,3600) if rain else random.randint(1800,2800)])
print('sample created')
