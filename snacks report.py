sold={}
kinds={}
l=[]
try :
 with open ("snacks.txt") as file :
     for line in file:
         data=line.split(',')
         name=data[0]
         snack=data[1]
         try:
             amount=int(data[2])
         except ValueError:
            continue
         l.append([name,snack,amount])
         sold[name]=amount
         if snack not in kinds:
             kinds[snack]=[name]
         else:
             kinds[snack].append(name)
 print(len(l))
 print('Sold: ',sold)
 print('Kinds: ',kinds)
 print(len(kinds['chips']))
except FileNotFoundError:
    print ("File not found.")
with open('big.txt','w') as filee:
  for data in 1:  
    filee.write(data[0]+'\n')
filee.close()
  
 
     
     
 
     
