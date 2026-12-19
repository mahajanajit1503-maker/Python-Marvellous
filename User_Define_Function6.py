def Addition(NO1 ,NO2):
  Result = 0
  Result = NO1+NO2
  return Result


def main():

  value1 =int(input("enter first no:"))
  value2 =int(input("enter second no :"))

  sum = Addition(value1,value2)
  print("addition is :",sum)


if __name__ == "__main__":
  main()