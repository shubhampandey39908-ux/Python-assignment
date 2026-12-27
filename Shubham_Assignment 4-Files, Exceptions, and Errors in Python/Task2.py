#Taking input from user

data_1=input('Enter text to write to the file: ')

#Writing the data_1 in output.txt.

with open('output.txt','wt') as fh:
    fh.write(data_1+'\n')
    print('Data successfully written to output.txt.')
#Appending in existing file output.txt.

with open('output.txt','at') as fh:
    data=input('Enter addition text to append: ')
    fh.write(data+'\n')

#Reading the file

with open('output.txt','rt') as fh:
    content=fh.read()
    print("\nfinal content of output.txt:")
    print(content)

exxit=input('Program ends here ')
