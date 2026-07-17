

import npuzzle
 

def findXPosition(env,size):
    # start from bottom-right corner of matrix
    for i in range(size - 1,-1,-1):
        for j in range( size- 1,-1,-1):
            if (env.read_tile(i, j) == None):
                return size - i


def is_solvable(env):

   size = 0 # velikost hrací desky
   stop = False

   #print(env.read_tile(2, 2))

   # určení royměrů hrací desky
   for i in range(3):
      for j in range(3):
         #print(i,j)
         if env.read_tile(i, j) != None and env.read_tile(i, j) > 8:
            size = 4
            #print(env.read_tile(i, j))
            stop = True
            break
      if stop == True:
         break

   if size != 4:
      size = 3
   

   # pokud je hrací plocha rozměrů 3 
   if size == 3:
      inv_count = 0
      empty_value = None
      start_pos = [0,0]
      for k in range(9):
         temp = start_pos[1] +1 
         
         for i in range(start_pos[0],3):
            for j in range( temp,3):
               #print(env.read_tile(start_pos[0], start_pos[1]),env.read_tile(i, j),inv_count)

               if env.read_tile(start_pos[0], start_pos[1]) != empty_value and env.read_tile(i, j) != empty_value and env.read_tile(start_pos[0], start_pos[1]) > env.read_tile(i, j):
                  inv_count += 1
            temp = 0
         #start_pos[1] = temp
         #print(start_pos)
         start_pos[1] += 1
         
         if start_pos[1] == 3:
            start_pos[0] += 1
            start_pos[1] = 0
         
      """
      for i in range(3):
         for j in range(3):
            for l in range(i,3):
               for n in range(j,3):
                  print()
      """

      #print(inv_count)
      return (inv_count % 2 == 0)

   if size == 4:
      #print("aa")
      inv_count = 0
      empty_value = None
      start_pos = [0,0]
      for k in range(9):
         temp = start_pos[1] +1 
         
         for i in range(start_pos[0],4):
            for j in range( temp,4):
               #print(env.read_tile(start_pos[0], start_pos[1]),env.read_tile(i, j),inv_count)

               if env.read_tile(start_pos[0], start_pos[1]) != empty_value and env.read_tile(i, j) != empty_value and env.read_tile(start_pos[0], start_pos[1]) > env.read_tile(i, j):
                  inv_count += 1
            temp = 0
         #start_pos[1] = temp
         #print(start_pos)
         start_pos[1] += 1
         
         if start_pos[1] == 3:
            start_pos[0] += 1
            start_pos[1] = 0      

      k = (inv_count % 2 == 0)
      #print(k)
      pos = findXPosition(env,size)
      if (pos & 1):
         k = not k
         return k
      else:
         return k


   #print(env.read_tile(3, 3))
   #print(size)
      return 





"""
if __name__=="__main__":
   env = npuzzle.NPuzzle(4) # env = npuzzle.NPuzzle(4)
   env.reset()
   env.visualise()
   # just check
   print(is_solvable(env))
"""
