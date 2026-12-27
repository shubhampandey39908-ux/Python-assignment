exist=True

#Opening file in try block

try:

    with open("sample.txt",'rt') as fh:
        data= fh.read()
        print(data,type(data),sep='\n')

#Handling error in except block

except FileNotFoundError:

    print("Error: The file 'sample.txt' not found")

    with open("sample.txt",'xt') as fh:
        fh.write("Reading file contents:\n")
        fh.write('Line 1: This is sample text file')
        fh.write('\nLine 2: It contains multiple lines')
        exist=False
#Else block executed if file is already existed
        
else:
    print("File already exist")

#irrespective of file existence finally always executes

finally:

    if exist==True:
        print("All good")

    else:
        print('file is created')
        with open("sample.txt",'rt') as fh:
            data= fh.read()
            print(data,type(data),sep='\n')
    exxit=input('End of code:')
        
