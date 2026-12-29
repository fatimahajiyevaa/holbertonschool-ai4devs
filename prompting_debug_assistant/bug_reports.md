Bug Reports

Bug Report 1 - bug1.py

File Name: bug1.py

Bug Summary: The program had a syntax error in the last print statement.

Root Cause: The closing parenthesis was missing from print(city. Python could not understand the incomplete statement.

Resolution: AI suggested adding the missing closing parenthesis. The corrected statement was print(city). No additional manual code changes were needed.

Lessons Learned: Always check that opening and closing parentheses match when writing Python code.


Bug Report 2 - bug2.py

File Name: bug2.py

Bug Summary: The program crashed when trying to divide two numbers.

Root Cause: The second number was zero, which caused a ZeroDivisionError.

Resolution: AI suggested checking whether the second number is zero before performing division. An if/else condition was added to handle both cases. No additional manual code changes were needed.

Lessons Learned: Always check input values before performing mathematical operations that may cause runtime errors.


Bug Report 3 - bug3.py

File Name: bug3.py

Bug Summary: The program displayed an incorrect result when adding three numbers.

Root Cause: The program calculated the sum correctly, but used subtraction instead of the result variable in the final print statement.

Resolution: AI suggested printing the result variable instead of the subtraction expression. The final statement was changed to print(result). No additional manual code changes were needed.

Lessons Learned: Always make sure that the displayed result matches the calculation performed by the program.


Bug Report 4 - bug4.js

File Name: bug4.js

Bug Summary: The program did not print the number 10 when counting from 1 to 10.

Root Cause: The for loop used the condition i < end, which stopped the loop before reaching 10.

Resolution: AI suggested changing the loop condition to i <= end. This allowed the loop to include the final number. No additional manual code changes were needed.

Lessons Learned: Pay attention to loop boundaries and test the first and last values to avoid off-by-one errors.


Bug Report 5 - bug5.c

File Name: bug5.c

Bug Summary: The program accessed an invalid array index while calculating the sum of five numbers.

Root Cause: The loop used i <= 5, but the valid array indexes were only from 0 to 4.

Resolution: AI suggested changing the loop condition to i < 5. This prevented the program from accessing an index outside the array. No additional manual code changes were needed.

Lessons Learned: Remember that C array indexes start at zero. Always make sure loops stay within the valid array boundaries.
