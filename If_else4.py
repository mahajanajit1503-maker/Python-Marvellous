Age = int(input(" Enter Your AGE : "))

if((Age>=0) and (Age<=10)):
  print(" Ticker price : FREE ")
elif((Age>=11 )and(Age<=40)):
  print(" Ticker price : 1000 ")
elif((Age>=41 )and(Age<=65)):
  print(" Ticker price : 700 ")
else:
  print(" Ticker price : 500 ")
