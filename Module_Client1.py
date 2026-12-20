#  module is a simple .py file it cointain set of simmler function's in it 

import Arithmatic

def main():

  value1 =int(input("enter first no:"))
  value2 =int(input("enter second no :"))

  Ans = Arithmatic.Addition(value1,value2)
  print("addition is :",Ans)


  Ans = Arithmatic.Substraction(value1,value2)
  print("Substraction is :",Ans)


if __name__ == "__main__":
  main()