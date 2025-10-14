import random

casez = ["rock", "paper", "scissors"]
user_score = 0
AI_score = 0
user_answer = None
score = {"User":0, "AI":0}

Key_list = list(score.keys())


Name = input("enter your name:")

while True:
	user= input("rock, paper, scissors:")
	AI_answer = random.choice(casez)
	print(Name + ":" + user)
	print("Bot:" + AI_answer)
	Val_list = list(score.values())
	Val_list.sort(reverse=True)

	if user == "rock" and AI_answer == "scissors":
		user_score += 1
		score["User"] = user_score
		print(score)

	elif user == "rock" and AI_answer == "paper":
		AI_score += 1
		score["AI"] = AI_score
		print(score)

	elif user == "rock" and AI_answer == "rock":
		print(score)

	elif user == "scissors" and AI_answer == "rock":
		AI_score += 1
		score["AI"] = AI_score
		print(score)

	elif user == "scissors" and AI_answer == "scissors":
		print(score)

	elif user == "scissors" and AI_answer == "paper":
		user_score += 1
		score["User"] = user_score
		print(score)

	elif user == "paper" and AI_answer == "rock":
		user_score +=1
		score["User"] = user_score
		print(score)

	elif user == "paper" and AI_answer == "paper":
		print(score)

	elif user == "paper" and AI_answer == "scissors":
		AI_score += 1
		score["AI"] = AI_score
		print(score)


	elif user not in casez:
		raise ValueError("the entered text is not amongst the options")

	for x in Val_list:
		if 4 in Val_list:
			winner_val = Val_list.index(4)
			winner_key = Key_list[winner_val]

			print(f"The winner is " + winner_key)
