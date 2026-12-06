# pattern 
# * * * 
# * * 
# * 
n = 3 
for i in range(n) : 
    for j in range(n-i) :  
        print("*",end = " ") 
    print() # this is similar to count << endl in cpp 


# pattern n = 3  
# * * 
# * 

for i in range(n) : 
    for j in range(1, n-i) : 
        print("*", end="") 
    print()