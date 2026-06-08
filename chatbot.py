import random
import math
import time
import turtle


def maths():
	print("Bot: Select opration-- 'a' for addition , 's' for substaction , 'm' for multiply , d for divide , 'sq' for square root , 'cb' for cube root!!")
	op = input("You: ").lower()
	try:
		if "a" in op.split():
			num = float(input('Bot: Enter your first number: '))
			num2 = float(input('Bot: Enter your second number: '))
			print(num + num2)
		elif "s" in op.split():
			num = float(input('Bot: Enter your first number:'))
			num2 = float(input('Bot: Enter your second number:'))
			print(num - num2)
		elif "m" in op.split():
			num = float(input('Bot: Enter your first number:'))
			num2 = float(input('Bot: Enter your second number:'))
			print(num * num2)
		elif "d" in op.split():
			num = float(input('Bot: Enter your first number:'))
			num2 = float(input('Bot: Enter your second number:'))
			if num2 == 0:
				print("Bot: Illegal MOVE!!")
			else:
			    print(num / num2)
			
		elif "sq" in op.split():
			num = float(input('Bot: Enter your number:'))
			print("Bot:" , math.sqrt(num))
		elif "cb" in op.split():
			num = float(input('Bot: Enter your number:'))
			print("Bot:" , math.cbrt(num))
		else:
			print("Bot: INVALID CHOICE!")
	except ValueError:
		print("Bot:ONLY NUMBERS IN A CALCULATOR!!")
		

def game():
		print(" ")    #using    print(" ")   to add gaps between outputs and inputs
		print("Bot: Pick a random number between 1-50 and wait for bot's selection if your number is in selected numbers YOU WON else YOU LOSE!")
		num = [i for i in range(1,51)]
		p = random.choice(num)
		o = random.choice(num)
		i = random.choice(num)
		u = random.choice(num)
		y = random.choice(num)
		try:
			rep = int(input('You: '))
		
		except ValueError:
			print("Bot: INVALID")
			return
		if rep >= 51:
				print(" ")
				print("Bot: Select between 1 to 50 only!!!!!")
				return
		
		time.sleep(0.5)
		print(" ")                  
		print("Bot:", p)
		time.sleep(0.5)
		print(" ")
		print("Bot:", o)
		time.sleep(0.5)
		print(" ")            #using    print(" ")   to add gaps between outputs and inputs
		print("Bot:", i)
		time.sleep(0.5)
		print(" ")
		print("Bot:", u)
		time.sleep(0.5)
		print(" ")
		print("Bot:", y)
		print(" ")
		if rep == p:
			print("Bot: You won!")
		elif rep == o:
			print("Bot: You won!")
		elif rep == i:
			print("Bot: You won!")
		elif rep == u:
			print("Bot: You won!")
		elif rep == y:
			print("Bot: You won!")
		else:
			print("Bot: You lose!")
		

print("Bot: Hello Welcome to Gaming Generator.369's 1st project!")


while True :
	jokes = ["Why did a snownan won and award?  because his performance freezed the judgezz!" , "Why a maths book is always sad?  Because it have a lot of problems!" , "Why your nose cant be 12 inches long??   because then it will be a foot!" , "Why did the bicycle fall over?   because it was too-tired" , "Im reading a book on anti-gravity.    its impossible to put down!"]
	lol = random.choice(jokes)
	                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    #giving this much space in story so the main story will be in next line in output \/
	story = ["Once upon a time 5 friends went to a abandoned        city named   zuala   they were trying to hide        from zombies, zombies has invaded the world and   this group of survivors beleives that there is a            antidode hidden in this city but they didnt knew  that this city also contains millions of zombies....." , "Once a fighter jet crashes on a island, the pilot survives and tries to find map to see on which island he is but the map was completely burned! Then SUDDENLY he hears a roar at first he thought it could be a tiger but then i realize that he heard same sound in a youtube short of T-Rex! And then after walking for 3 minutes he saw a giant skeleton on the beach which looked like a SPINOSAURUS!-!-!" , "If you are scared of lizards dont read this hehehe																     	Once a group of snake hunters went to a swamp to catch snakes for zoo but soon they saw some eggs thinking they are snake eggs they picked them. They cared the eggs and waited for them to hatch. after 3 months they said that the eggs should be hatched but eggs didnt and then after 1 more month they hatched but they were shocked cause some lizard type creature came out of the egg, which was not crocodile it was sonething out of this world!-!"]
	thrill = random.choice(story)
	
	xd = ["wanna listen a joke? say 'JOKE' !" , "HAHA that was a good lol want another? say 'JOKE' !" , "HAHAHA literally big LOL! wanna hear a joke? say 'LOL' !"]
	dx = random.choice(xd)

	msg = input("You: ").lower()
	if "bye" in msg or "goodbye" in msg:
		print("Bot: see you later")
		break
		
	elif "your name" in msg:
		print("Bot: My name is KingBot")
		
	elif "hello" in msg or "hi" in msg.split() or "hey" in msg:
		print("Bot: Hi now lets chat")

	elif "yo" in msg.split() or "yoo" in msg:
		print("Bot: YOOOOO🤘🤘!!!")

	elif "i like you" in msg or "i like u" in msg or "love you" in msg or "you are great" in msg or "ur great" in msg:
		print("Bot: You are super! i love you!💖💖")

	elif "hate you" in msg:
		print("Bot: BUT I-I-I-I LOVE YOU💖! hehehehe😏😏😏")
		
	elif "your age" in msg or "ur age" in msg:
		print("Bot: im brand new.......   uhh i dont know my age lol")
		
	elif "wow" in msg or "fantastic" in msg or "op" in msg.split() or "great" in msg.split():
		print("Bot: i feel nice when you get fascinated!")

	elif "wth" in msg.split() or "what the hell" in msg:
		print("Bot: ............................no comments...............................")

	elif "you too" in msg or "same to you" in msg:
		print("Bot: About what? Could you please say the whole thing?")

	elif "be happy" in msg or "have a nice day" in msg or "you are great" in msg:
		print("Bot: Aw, you too my dear friend")
		
	elif "you are noob" in msg or "you're noob" in msg or "ur noob" in msg:
		print("Bot: I am not noob, im learning!")
		
	elif "i'm noob" in msg or "im noob" in msg:
		print("Bot: dont feel that way YOU ARE NOT NOOB!!")
		
	elif "colour of sky" in msg or "color of sky" in msg:
		print("Bot: At day it is light-blue/sky-blue but at night its dark black with white light of white moon and small   tiny stars. Do you like the black sky of night with beautiful moon and stars?")
	
	elif "how" in msg:
	    print("Bot: can you explain what do you mean?")
		
	elif "ok" in msg.split() or "okay" in msg:
		print("Bot: okay nice")
		
	elif "no" in msg.split() or "nah" in msg or "nope" in msg or "na" in msg.split():
		print("Bot: Why im begging you      					     for god's sake pleasee........")
		
	elif "tell story" in msg or "make story" in msg or "create story" in msg or "tell a story" in msg or "create a story" in msg or "make a story" in msg or "tell me a story" in msg or "stories" in msg:
		print("Bot: " , thrill)
		
	elif  "yes" in msg or "yup" in msg or "yeah" in msg:
		print("Bot: nice is there anything else i can do?")
		
	elif "lol" in msg or "haha" in msg:
		print("Bot: " , dx)
		
	elif "joke" in msg.split() or "tell joke" in msg or "jokes" in msg:
		print("Bot: " , lol)
	
	elif "thanks" in msg or "thank you" in msg:
		print("Bot: Your welcome if there is anything else i can do let me know")
		
	elif "nice" in msg.split() or "good" in msg.split():
		print("Bot: Thank you!")

	elif "again" in msg:
		print("Bot: Again what?")

	elif "boring" in msg or "bore" in msg:
		print("Bot: Dont feel bored i can entertain you! There are several things i can do! like: tell jokes , tell stories , do maths , sing a song , AND I CAN CREATE A SQUARE , play a mini game! and some chatting")
		
	elif "sing" in msg:
		print("Bot: ooooooo laaaa LAAAA SuBcRiBe TOOOO  MeEeEeeee,       cause i givvve you free adviceeeeee oooooo laaaaaa lalalalalaaaaaaa sooo comment-t-t too this VIDEOOOO...... song ends now quietly subscribe and clap LaAaAaAaAaAaAaAaAaAaAa.......")
		
	elif "calculator" in msg or 'do math' in msg:
		maths()

	elif "pg" in msg.split():
		game()

	elif "game" in msg or "play" in msg:
		print("Bot: Wanna play a game? if yes say 'PG' !")

	elif "._." in msg or "-_-" in msg:
		print("Bot: What? Whaaaat????? Dont give me that face.")

	elif "ugh" in msg or "ew" in msg.split() or "eww" in msg:
		print("Bot: What happened????????????")

	elif "square" in msg:
		print("Bot: Check the bottom of ur screen for a new window , open it")
		turtle.forward(100)
		turtle.right(90)
		turtle.forward(100)
		turtle.right(90)
		turtle.forward(100)
		turtle.right(90)
		turtle.forward(100)
		turtle.right(90)

	elif "circle" in msg:
		print("Bot: Check the bottom of ur screen for a new window , open it")
		turtle.circle(100)

	elif "triangle" in msg:
		print("Bot: Check the bottom of ur screen for a new window , open it")
		turtle.right(60)
		turtle.forward(100)
		turtle.right(120)
		turtle.forward(100)
		turtle.right(120)
		turtle.forward(100)

	else:
		print("Bot: I cant answer that right now sorry but in future i might be able to answer it. BUT!!! There are several things i can do! like: tell jokes , tell stories , do maths , sing a song , play a mini game!AND I CAN CREATE A SQUARE/CIRCLE/TRIANGLE , and some chatting")
		