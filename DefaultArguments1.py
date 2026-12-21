def Area( Radius , PI ):
  Result = None
  Result = Radius * Radius *PI
  return Result


def main():
  Ans = Area(10.5 , 3.14)
  print(Ans)

  Ans = Area( 3.14 , 10.5 )   # answer is diffrent bec 3.14 can enter radius
  print(Ans)

  Ans = Area(PI=3.14, Radius=10.5) # we can do solve this issue use Keyword 
  print(Ans)

if __name__ == "__main__":
  main()