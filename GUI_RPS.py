	# problems:
           # not showing rps pics immideatly/ very laggy and slow(fixed= forgot to update pygame screen)
           # problem with showing score with tallys

import pygame
import math
import random

pygame.init()


# create screen
WIDTH, HEIGHT = 800 , 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock paper scissors")

# button variables
rect_coords = (25, 450, 225, 90)
word_x = 60
word_y = 30
GAP = 2
casez = []
startx = round((WIDTH - (rect_coords[2] + GAP) * 3) / 2)
starty = 450
case_wordz = ["Rock", "Paper", "Scissors"]


for i in range(3):
	x = startx + GAP * 2 + ((rect_coords[2] + GAP) * (i % 3))
	y = starty + ((i // 3) * (rect_coords[2] + GAP))
	casez.append(pygame.Rect(x,y,rect_coords[2], rect_coords[3]))
print(casez)

AI_tally_show = None
User_tally_show = None

# game speed
FPS = 120
clock = pygame.time.Clock()

# colors
WHITE = (255,255,255)
ORANGE = (255,165,0)
BLACK = (0,0,0)

# fonts
BUTTON_FONT = pygame.font.SysFont("comicsans", 40, bold=True, italic=True)
WORD_FONT = pygame.font.SysFont("comicsans", 50)
TITLE_FONT = pygame.font.SysFont("comicsans", 40)
NAME_FONT = pygame.font.SysFont("comicsans", 70)
SCORE_FONT = pygame.font.SysFont("comicsans", 70)

# game variables
user_score = 0
AI_score = 0

# load images
case_images = []
for i in range(6,9):
	image_load_1 = pygame.image.load(str(i) + ".png")
	case_images.append(image_load_1)
#print(case_images)

def draw():
	# draw bg
	win.fill(WHITE)

	# draw name
	text = NAME_FONT.render("YOU", 1, ORANGE)
	win.blit(text, (150,160))
	text = NAME_FONT.render("BOT", 1, ORANGE)
	win.blit(text, (550,160))

	# draw buttons
	for case in casez:
		pygame.draw.rect(win, ORANGE, case)

	text = WORD_FONT.render("ROCK", 1, WHITE)
	win.blit(text, (120, 477))
	text = WORD_FONT.render("PAPER", 1, WHITE)
	win.blit(text, (345, 477))
	text = WORD_FONT.render("SCISSORS", 1, WHITE)
	win.blit(text, (540, 477))

running = True
while running:
	# hey game! run at FPS speed
	clock.tick(FPS)

	# call the draw function 
	draw()

	# quit the game/close the screen
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False

		# getting mouse position 
		if event.type == pygame.MOUSEBUTTONDOWN:
			mouse_pos= pygame.mouse.get_pos()
			# unpacking mouse pos to and y
			m_x, m_y = mouse_pos
			
			# AI choice
			AI_choice = random.choice(casez)
			
			# collision detection
			case_index = None
			for case in casez:
				# case must be a rectangle object!!!
				if case.collidepoint((m_x,m_y)):
					case_index = case

				# situations
			if case_index == casez[0] and AI_choice == casez[0]:
				print("TIE")
				win.blit(case_images[0], (155,220))
				pygame.display.update()
				win.blit(case_images[0], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[1] and AI_choice == casez[1]:
				print("TIE")
				win.blit(case_images[1], (155,220))
				pygame.display.update()
				win.blit(case_images[1], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[2] and AI_choice == casez[2]:
				print("TIE")
				win.blit(case_images[2], (155,220))
				pygame.display.update()
				win.blit(case_images[2], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)
				
			elif case_index == casez[0] and AI_choice == casez[1]:
				AI_score += 1
				print("bot:" + str(AI_score))
				win.blit(case_images[0], (155,220))
				win.blit(case_images[1], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[1] and AI_choice == casez[2]:
				AI_score += 1
				print("AI:" + str(AI_score))
				win.blit(case_images[1], (155,220))
				win.blit(case_images[2], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[2] and AI_choice == casez[0]:
				AI_score += 1
				print("AI:" + str(AI_score))
				win.blit(case_images[2], (155,220))
				win.blit(case_images[2], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[0] and AI_choice == casez[2]:
				user_score += 1
				print("user:" + str(user_score))
				win.blit(case_images[0], (155,220))
				win.blit(case_images[2], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[1] and AI_choice == casez[0]:
				user_score += 1
				print("user:" + str(user_score))
				win.blit(case_images[1], (155,220))
				win.blit(case_images[0], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

			elif case_index == casez[2] and AI_choice == casez[1]:
				user_score += 1
				print("user:" + str(user_score))
				win.blit(case_images[2], (155,220))
				win.blit(case_images[1], (555,220))
				pygame.display.update()
				pygame.time.delay(2000)

	if user_score or AI_score != 0:
		text = WORD_FONT.render(str(user_score), 1, BLACK)
		win.blit(text, (190,130))
		text = WORD_FONT.render(str(AI_score), 1, BLACK)
		win.blit(text, (590,130))
		pygame.display.update()
		pygame.time.delay(2000)
		

#	if AI_score or user_score == 3:
##		win.fill(BLACK)
#		text = SCORE_FONT.render("GAME OVER!!!", 3, ORANGE)
#		win.blit(text, (250,300))
#		pygame.display.update()

	pygame.display.update()

pygame.quit()