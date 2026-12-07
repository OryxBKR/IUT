#1.a.b.c. il y a 10 cours de mr Nectoux

#2.a.b.

import csv
from datetime import datetime

from csv_ical import Convert

with open('ADECal.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    list_calen = list(r)
    


list_calen.append(['SAE15: test', '2022-01-05 13:00:00+00:00', '2022-01-05 17:00:00+00:00', 'RT1Turing2\nRT1Turing2\nNECTOUX ANTOINE\n(Exported :02/01/2022 13:55)', 'RT-Labo reseaux 2'])
print(list_calen)

with open('ADECal_modifie.csv', 'w', newline='', encoding='utf-8') as f:
    csv.writer(f).writerows(list_calen)

convert = Convert()
convert.read_csv('ADECal_modifie.csv')

for event in convert.csv_data:
    event[1] = datetime.fromisoformat(event[1])
    event[2] = datetime.fromisoformat(event[2])

convert.make_ical(csv_configs={
    'CSV_NAME': 0,
    'CSV_START_DATE': 1,
    'CSV_END_DATE': 2,
    'CSV_DESCRIPTION': 3,
    'CSV_LOCATION': 4,
})
convert.save_ical('ADECal_modifie.ics')
