from csv_ical import Convert

convert = Convert()
convert.ICS_FILE_LOCATION = 'file.ics'
convert.CSV_FILE_LOCATION = 'file.csv'

convert.read_ical(convert.ICS_FILE_LOCATION)

convert.make_csv()
convert.save_csv(convert.CSV_FILE_LOCATION)
