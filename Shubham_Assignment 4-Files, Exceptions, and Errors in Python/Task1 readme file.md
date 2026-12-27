##### 1.Title

* Here in program we are opening a txt file and reading it.
* If the txt file doesn't exist we are creating a new one.
* After creating we are reading(printing) it with respective functions.
* We are writing code with error handling.

##### 

##### 2.What program does



* Setting a button exist as \*\*True-\*\*its help when file doesn't exist and we have to print(read) file data in finally block using if else statement with button exist.

###### 1.Try block



* We are opening file the with statement in rt mode with file handler as fh.
* With read() function we are reading data and assigning it to a variable after it we are printing it.
* We are anticipating error in try block it file doesn't exist flow goes to except block.

###### 2\. Except block



* In except block we are opening sample.txt with xt mode in with statement.
* After opening we are writing few lines with the help of write() function.
* In the parentheses () we are writing \\n-new line because its help us to maintain our data line by line otherwise or content got mixed with previous data.
* and finally we are assigning exist= False, to print the data in finally block.



###### 3.Else block



* else block executes if except block doesn't executes
* its prints that file already exist.



###### 4.Finally block



* In finally bock we check the value of exist button with if statement if the exist value is True its means the sample.txt file already existed except block doesn't executes and data of the sample.txt file is already fetched in try block.
* In else block if exist variable value is other than True then in else block the data of sample.txt file is fetched by read() function and printed after it.
* exxit=input()-Its helps us to keep open the console after execution of code to see the result.



##### 3.How to run?



###### 1.How to Run it in Python 3.1x IDLE?

* Open Python IDLE (3.1x).
* Click File → New File.
* Type or paste the Python code into the editor.
* Save the file with a .py extension (for example, program.py).
* Click Run → Run Module or press F5.
* The program output will appear in the Python Shell window.

###### 

###### 2\. How to run it in windows PowerShell or command prompt?

* save the Python file as program.py.
* Open Command Prompt or PowerShell.
* Paste the file as path in PowerShell-"C:\\Users\\hp\\OneDrive\\Desktop\\course\\Shubham\_Assignment 4-Files, Exceptions, and Errors in Python\\Task1.py"
* File starts running



###### 3\. How to run it in PyCharm?

* Open PyCharm.
* Create a new project or open an existing project.
* Create a new Python file.
* Paste the Python code into the file and save it.
* Right-click the file in the Project panel.
* Select Run 'program'.
* The output will appear in the Run window at the bottom of PyCharm.

##### 

##### 5\. Expected output

*hello*

*We are learning Python*

&#x20;*Thanks*

*<class 'str'>*

*File already exist*

*All good*



