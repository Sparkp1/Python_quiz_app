Project: Quiz Application with Python
Difficulty: Beginner
Purpose: Familiarize with:-
		- Taking user input
		- Organizing data in lists, tuples, dicts
		- Using if statements to check different conditions
		- Repeating actions with for and while loops
		- Encapsulating code with functions

Overview:
Start by creating a basic Python quiz application that’s only capable of asking a question, collecting an answer, and checking whether the answer is correct. From there, you’ll add more and more features in order to make your app more interesting, user-friendly, and fun.

Procedure:
	- Create a basic application that can ask multiple-choice questions.
	- Make the app more user-friendly by improving how it looks and how it 	  handles user errors.
	- Refactor the code to use functions.
	- Separate question data from source code by storing questions in a 	  dedicated data file
	- Expand the app to handle multiple correct answers, give hints, and 	  provide explanations.
	- Add interest by supporting different quiz topics to choose from.

Progress:
Round-1: Asking questions

	Realize that the sensei quesitions and answers can be entered 	with 2 		simple input commands. 

	Then another input command for the user to enter the answer.
	
	Then we need an if command to compare the user answer with the sensei 			answer to tell if its right. 

	Realize we also need an ifelse to correct the user for the wrong answer.
	
	Notice how user input is always a string by default.

	The Don't Repeat Yourself (DRY) Principle. 

	Realize that the sensei's input can simply be stored in a dict, NO, in a 	list of tuples.

	BIG REALIZATION-- sensei doesn't have to input the questions, sensei can 	just hard code the questions.

	Realize da advantages of using dict over tuples dere. 

	
Round-2: Making da application user friendly
	
	First of all tings don't look nice rigt now.
	We need some blank lines and da question sould come before da answers. 	(DONE)
	Also da 0,1,2,3 number for da answers is quite jarring. (DONE)
	We also sould ave separate lines for da answers. (DONE)

	Added score system.

	Added error andling so users can't answer options not given.

	Added randomess to question order as well as MCQ answer order.

Round-3: Organizing code wit functions
	Da code consists of 3 main parts:
	1) Preprocessing 2) Process 3) Postprocess

	In da Preprocessing part we simply define da required libraries,
	define da questions,
	determine da no. of questions to be asked,
	and take a random sample of questions.

	All dis Preprocessing stuff will now be done by da 'prepare_questions' 	functions dat will take 2 inputs: da actual questions (dict object) and max no. of questions in a quiz.

	prepare_questions(questions, num_questions)

	Den output a randomized list of questions, wile setting up da num_questions global variable.

	Realize dat da list produced ere from da dict QUESTIONS looks like dis:
	[
  		("Which keyword do you use to loop...", ["for", "while","each", "loop"]),
  		("What's the purpose of zip()", [...]),
  		...
	]
	

	Next we gotta deal wit da Process part. It needs to do da following:
	Pick out the correct answer from the list of alternatives
		1) Shuffle the alternatives
		2) Print the question to the screen
		3) Print all alternatives to the screen
		4) Get the answer from the user
		5) Check that the user’s answer is valid
		6) Check whether the user answered correctly or not
		7) Add 1 to the count of correct answers if the answer is correct
	A lot of stuff to do now, so we can modularize and break it down to 2 or 3 elper functions.

	Our first elper function is get_answer(question,alternatives) which deals with (3) to (6) that is things about interacting with the user.
	
	It takes da previously setup randomized questions and da alternatives answers as input.
	Den prepares a dict called labelled_alternatives consisting of da alternative answers wit labels added.
	It prints da questions and labelled answers, den takes da answer input from da user.

	Then our second helper function has to pick out the correct answer and shuffle the answers. Its called: ask_question(question, alternatives)

	Now our last helper function run_quiz() basically makes use of the previously defined functions to run the whole thing.
	