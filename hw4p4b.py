from math import exp
import os

# my file is ct8 with public key in pk8

# public key is (n,e) where 1<e<phi(n) and gcd (phi(n),e)=1
# secret key d is the inverse of e mod phi(n)

# path to public key: /project/web-classes/Fall-2025/csci5471/hw4/vanilla/pk8
# used openssl to get the modulus and exponent

def readInCPK():
   print("Reading in cipher and public key...")
   with open('/project/web-classes/Fall-2025/csci5471/hw4/vanilla/ct8', 'rb') as f:
      c = f.read()
   with open('pk.txt','r') as f:
      t = f.read()
   return c, t

def readInFiles():
   print("Reading in files...")
   path = "/project/web-classes/Fall-2025/csci5471/hw1/db/"
   texts = [] # array of texts
   counter = 0
   for file in os.listdir(path):
      with open(os.path.join(path, file), 'rb') as f:
         texts.append(f.read())
         counter +=1
   print("Read in "+str(counter)+" files")
   return texts

# to get the modulus and exponent from the public key
def parse_pk(t):
   te = t.split('Modulus:\n')[1].split('\nExponent: ')
   eint = int(te[1].split('(')[0].strip())
   modhex = te[0].replace('\n','').replace(' ','').replace(':','')
   modint = int(modhex,16)
   return modint, eint

# checks if the file^e is the same as cipher
def check_same(f):
   # f should be int
   return pow(f,e, n) == int.from_bytes(cipher, byteorder='big')

def check_file(file):
   foundi = -1
   for i in range(len(file)-256):
      if check_same(int.from_bytes(file[i:i+256], byteorder='big')):
         foundi = i
         break
   return foundi

def check_all():
   for i in range(len(texts)):
      if i%100 == 0:
         print("Checked "+str(i)+" files so far")
      foundi = check_file(texts[i])
      if foundi != -1:
         print("Plaintext found in file "+str(os.listdir("/project/web-classes/Fall-2025/csci5471/hw1/db/")[i])+" at index "+str(foundi))
         return texts[i][foundi:foundi+256]
   return None
   

############# MAIN CODE
# read in cipher and public key
cipher, text = readInCPK()
# parse public key into modulus and exponent
n, e = parse_pk(text)

# read in the LAPDOGS files
texts = readInFiles()

# check all files for the one that matches the cipher
found = check_all()
# print the plaintext found
print(found)

'''
734.txt is the file that contains the plaintext

Found file in text 959 at index 560

b'E HERE THAT WALK AROUND BLUE LIKE MY CORVETTE ITS IN AND OUTSIDE BLUE ARE THE WORDS I 
SAY AND WHAT I THINK BLUE ARE THE FEELINGS THAT LIVE INSIDE ME IM BLUE DA BA DEE DA BA 
DAA IM BLUE DA BA DEE DA BA DAA I HAVE A BLUE HOUSE WITH A BLUE WINDOW BLUE IS THE '

'''