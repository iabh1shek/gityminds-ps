# pattern 
# - - * - - 
# - * * * - 
# * * * * * 
n = 3 
#  Solution for first half of the problem  
# space 
# relation : - loop will run from 0 to n-i-1 

# star 
# relation : - 1 , 3 , 5 
# i = 0* 2 + 1  , 1* 2 + 1 , 2* 2 + 1  
# relation : - (ith value )  * 2 + 1 
# j value will be (i*2 + 1 ) 
# condition for jth loop (i*2+1)........... 0, 0*2+1 (0, 1).....  0, 1*2+1....(0, 3).......0, 2*2+1...(0, 5)


# space 
# jth loop will run from (n-i-1, 0, -1) ... 3-0-1.. 2 ,   3-1-1 .... 1,   3-2-1.... 0  



for i in range(n) : 

    #space 
    for j in range(n-i-1) : 
        print("-", end=" ") 


    # star 
    for k in range(i*2 + 1) : 
        print("*", end=" ") 

    # # space 
    for l in range(n-i-1, 0, -1) : 
        print("-", end=" ")  
    print() 


# [2 , 1 , 2 ]    
# [1, 3 , 1 ] 
# [0, 5, 0 ]