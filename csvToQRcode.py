import qrcode
import csv
filename = "C:\\Mini_Projects\\arcsCardData.csv"
fields = []
rows = []

with open(filename, 'r',encoding="utf8") as csvfile:
    csvreader = csv.reader(csvfile)

    fields = next(csvreader)
    for i, row in enumerate(csvreader):
        img = qrcode.make(i)
        img.save('qrCodes\\qrCode%d.png' % i)
        rows.append(row)

    print("Total no. of rows: %d" % csvreader.line_num)

print('Field names are: ' + ', '.join(fields))

# print('\nFirst 5 rows are:\n')
# for row in rows[:5]:
#     for col in row:
#         print("%10s" % col, end= " ")
#     print('\n')

print("%10s" % rows[0][1], end=" ")

