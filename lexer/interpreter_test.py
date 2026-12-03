#Welcome! this is the interpreter test file. Run this file to see the output of the given practice programs
#this interpreter is intended for a basic language that can be used as an expression calculator
#to see the accepted grammar for this language, please read grammar.ebnf

#to run this file, ensure the desired test txt files are in the same folder as interpreter_test.py
# cd into this folder, then, in the terminal, type either:
# "& [your python.exe path] .\interpreter_test.py " to run the test using your systems full Python executable path (Windows)
# or "python interpreter_test.py" if Python is configured in PATH


# both the test programs and the assignment's given practice problems have been included. 
# by default, I have chosen to leave the only the tests I wrote uncommented. 
# to run the practice problems as well, uncomment Section 2
# the practice problems given needed to be modified to suit the grammar of my language
# the adjustments made leave the intended purpose of the test problems in tact. They are documented below, in the transcript,
# as well as in their individual txt files. 

#for transcript of the expected output of the test programs, see interpreter_test_transcript.txt

from interpeter import interpreter

# Section 1: Test Case Programs

six_test_programs = [
    "source_1_test.txt", # "x = 9;" standard variable assignment
    "source_2_test.txt", # "x = 5 * 1 + 2;" mixed precidence 
    "source_3_test.txt", # "x = 25; y = x;" variable lookup (y needs to reference x)
    "source_4_test.txt", # "x = 15; if (x > 10) {let x = 0; y = x;} else {y = 1;}" nested scope, shadowing, else
    "source_5_test.txt", # "i = 0; while (i < 6) i = i + 2;" while loop with iteration
    "source_6_test.txt", # "z = 15 / 0; //diving by 0" divide by zero error
]

counter = 0
for program in six_test_programs:
        counter += 1
        print("Test Program " + str(counter))
        print("Output: ")
        interpreter(program)



# Section 2: Provided Practice Problems P1-P5


#uncomment this section to test these as well. 

# five_practice_problems = [
#     "P1_test.txt", # "x = 2 + 3 * 4 - 10 / 2;" (precedence & associativity)
#     "P2_test.txt", # "x = (2 + 3) * (4 - 1);" (parenthesis override)
#     "P3_test.txt", # "x = 5; y = x * x + 1;" (variables, one scope)
#     "P4_test.txt", # "x = 10; if (x == 10) {let x = 2; y = x * x} y = x + 4;" (nested scope, shadowing) 
#     "P5_test.txt", # "a = 3; x = a + b;" (ERROR: undefined variable b)
# ]

# practice_counter = 0
# for practice_problem in five_practice_problems:
#         practice_counter += 1
#         print("Practice Problem P" + str(practice_counter))
#         print("Output: ")
#         interpreter(practice_problem)
        


# milestone_test_programs = [
#         #these were the test programs used for the previous milestone. For documentation purposes, I have included them.

#     "x = 9;",           #standard variable assignment
#     "x = 5 * 1 + 2;",   #mixed precidence 
#     "x = 25; y = x;",   #variable lookup (y needs to reference x)
#     "x = 10; if (x == 10) x = 100; y = x;",     #nested loop shadowing demonstration (outer binding is preserved)
#     "x = 1; if (x > 10) y = 1; else y = 15;",   #conditional with else
#     "x = 7; y = x; while (x == 7) x = 11; //break loop", #while loop with a nested scope, outer binding preserved after loop exited
#     "i=0; while (i<3) i=i+1;", #while loop with iteration
#     "x = 5 / 0;", #Divide by Zero runtime error

#     #additional test programs
#     "x = 2 + 3 * 4 - 10/2;",
#     "x = (2 + 3) * (4 - 1);",
#     "x = 5; y = x * x + 1;",
#     "x = 10; if (x == 10) x = 2; ",
#     "a = 3; x = a + b;",
#     "x = 10; if (x == 10) x = 2; y = x;"
    
# ]
