
from Arithmatic import Addition , Substraction

def main():

  value1 =int(input("enter first no:"))
  value2 =int(input("enter second no :"))

  Ans =Addition(value1,value2)
  print("addition is :",Ans)


  Ans =Substraction(value1,value2)
  print("Substraction is :",Ans)


if __name__ == "__main__":
  main()