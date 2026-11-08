# binary files 
'''
with  open("m.png","rb") as sf:
    with open("m1.png","wb") as df:
        chunk_count=1

        while chunk := sf.read(40):
            df.write(chunk)
            print(f"---Chunk # {chunk_count} ({len(chunk)} bytes)---")
            print(f"Byte preview : {chunk[:50]}" )
            print('-'*40)
            chunk_count+=1
print("\n File copy is completed : ")
'''
import os 
c=0
i=0
for files in os.walk("pattern_programs"):
    c+=len(files)

print("\n Total number of files : ",c,"\n")
print(f" Size of folder : ",os.path.getsize("pattern_programs"))
