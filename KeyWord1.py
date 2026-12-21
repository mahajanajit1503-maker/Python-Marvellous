def Display(Name,Marks,Age):
  print("Student Name :",Name)
  print("Student MArks :",Marks)
  print("Student Age :",Age)

def main():
  Display(Name="Shree",Age=34,Marks=89.90 )  #Keyword argument
 # Display(Name="Shree",Age=34, 89.90 ). -> not allowed
if __name__ == "__main__": 
  main()
