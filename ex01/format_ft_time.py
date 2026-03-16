import datetime
timerightnow = datetime.datetime.now()
x = (timerightnow - datetime.datetime(1970, 1, 1))
x = x.total_seconds()
print('Seconds since January 1, 1970:', format(x, ",.4f"),
      'or', format(x, ".2e"), 'in scientific notation')
print(timerightnow.strftime("%b %d %Y"))
