for i in range(6):
  for j in range(6):
    print("*",end=" ")
    j+=1
  print()
  i+=1

  for i in range(6):
      for j in range(i):
          print("*", end=" ")
      print()

for i in range(5,0,-1):
  for j in range(i):
    print("*",end=" ")
    j+=1
  print()
  i+=1

for i in range(6):
  for j in range(5-i):
    print("  ", end=" ")
  for k in range(i):
    print(" *",end=" ")
  print( )

for i in range(6):
  for j in range(i+1):
    print(" ", end=" ")
  for k in range(i,6):
    print("*",end=" ")
  print( )

for i in range(10):
  for k in range(10-i):
    print(end=' ')
  for j in range(i):
    print('*', end="  ")
  print()

for i in range(6,0,-1):
  for k in range(6-i):
     print(" ",end=" ")
  for j in range(i):
    print(" 8 ", end=" ")
  print()

for i in range(6,0,-1):
  for k in range(6-i):
     print(" ",end=" ")
  for j in range(i):
    print(" 8 ", end=" ")
  print()

for i in range(1,6):
  for k in range(5-i):
    print(" ",end=" ")
  for j in range(i):
    print("* ", end=" ")
  print()

for i in range(4,0,-1):
  for k in range(5-i):
    print(" ",end=" ")
  for j in range(i):
    print("* ", end=" ")
  print()

n = 5  # height of the diamond

# Upper half
for i in range(1, n + 1):
    # Print leading spaces
    for k in range(n - i):
        print(" ", end="")
    # Print stars with space
    for j in range(i):
        print("* ", end="")
    print()

# Lower half
for i in range(n - 1, 0, -1):
    # Print leading spaces
    for k in range(n - i):
        print(" ", end="")
    # Print stars with space
    for j in range(i):
        print("* ", end="")
    print()
