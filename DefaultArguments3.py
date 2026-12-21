
# note -  we should be declared default argumrnt at the (end ) 

def Area( PI = 3.14 , Radius  ):  #Error 
  Result = None
  Result = Radius * Radius *PI
  return Result


def main():
 Ans = Area(10.5) 
 print(Ans)

 Ans = Area(10.5,7.5)   
 print(Ans)

 Ans = Area(PI=7.5 , Radius=10.5)
 print(Ans)


if __name__ == "__main__":
  main()