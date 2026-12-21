def Area( Radius , PI = 3.14 ):   # we can do Pi declare(( Default ))
  Result = None
  Result = Radius * Radius *PI
  return Result


def main():
 Ans = Area(10.5) # give only one parameter(( enter in radius))
 print(Ans)

 Ans = Area(10.5,7.5)   # 7.5 can overlap / override on default parameter
 print(Ans)

 Ans = Area(PI=7.5 , Radius=10.5)
 print(Ans)


if __name__ == "__main__":
  main()