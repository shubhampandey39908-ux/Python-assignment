##### 1.Title



* The program is about opening a output.txt file with xt mode,at mode and rt mode to create write append and read the file, this is about basic file handling operations.

##### 2.What program does?



* we are taking texts inputs from user.
* we are opening file in xt by with statement and handling it with fh file handler.
* in with statement we are writing some content by fh.write() and putting user input between parentheses.
* Then we are opening file with at mode to append some content in existing file with help of write() function.
* Then we are opening file with rt mode and reding the content with read() function and assigning it to a variable.
* at last printing the variable by print() statement.

##### 

##### 3\. How does program works and function used?



* input()- with the help of these we takes input given by user



* with open() as fh:---here **with** is a special statement where it is used in three part here open() is used to open different file in different modes and fh is here in place of file handler (can be of any valid names).



* write()- it is used to write content in opened file and fh.write() where fh is file handler assumed it as a hand which writes with write() and fetch with read().



* **MODES-**

  1. **wt- here wt mode used to open file to overwrite previous content and it can also create file if file doesn't exist and t stands for text.**
  2. **at- here at mode is for appending mens write something without erasing the previous data it can also create a file.**
  3. **rt- here rt for read text used to read the opened file**



* print()- used to print the data for screen.





##### 4.How to run?



1. ###### How to Run it in Python 3.1x IDLE?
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
* Paste the file as path:-"C:\\Users\\hp\\OneDrive\\Desktop\\course\\Shubham\_Assignment 4-Files, Exceptions, and Errors in Python\\Task2.py"
* File starts running

###### 

###### 3\. How to run it in PyCharm?

* Open PyCharm.
* Create a new project or open an existing project.
* Create a new Python file.
* Paste the Python code into the file and save it.
* Right-click the file in the Project panel.
* Select Run 'program'.
* The output will appear in the Run window at the bottom of PyCharm.



##### 5\. Expected output



*Enter text to write to the file: Adobe*

*Data successfully written to output.txt.*

*Enter addition text to append: file*



*final content of output.txt:*

*Adobe*

*file*



**Program ends here**



