import pygame
import random
from PIL import Image, ImageDraw, ImageFont
#Need to create a class that will house my button objects
#Initialization Logic
pygame.init()
screen_width = 500
screen_height = 500

screen = pygame.display.set_mode([screen_width,screen_height])
font = pygame.font.Font("emmasophia.ttf",20)
title = pygame.image.load("title.png").convert_alpha()
title = pygame.transform.scale(title, (200,200))

class Button:
    def __init__(self, text, x_pos, y_pos, enabled):
        self.text= text
        self.x_pos= x_pos
        self.y_pos = y_pos
        self.enabled = enabled

        self.draw()
    
    def draw(self):
        button_text = font.render(self.text, True, 'white')
        button_shape = pygame.rect.Rect((self.x_pos,self.y_pos), (250,40))

        if self.check_click():
            color = (64,224,208)
        elif button_shape.collidepoint(pygame.mouse.get_pos()):
            color = (255,160,245)
        else:
            color = (255,128,114)


        pygame.draw.rect(screen,color, button_shape, 0, 5)
        pygame.draw.rect(screen, (255,255,255,255),button_shape, 2, 5)
        #1 TODO: add functionality to make the button color change depending on if the user has clicked/is hovering over it
        # And maybe a sound, if there's time
        screen.blit(button_text,(self.x_pos, self.y_pos + 3))
    
    #2 TODO: Connect the button object to create_fortune() so that when it is pressed it creates the image properly
    #3 TODO: Add flair with a drawn title, image background etc.
    
    def check_click(self):  
        mouse_pos= pygame.mouse.get_pos()
        left_click= pygame.mouse.get_pressed()[0]
        button_rect = pygame.rect.Rect((self.x_pos, self.y_pos),(250,40))
        
        if left_click and button_rect.collidepoint(mouse_pos) and self.enabled:
            return True
        else:
            return False

#also need to create some kind of system for user inputting text to be placed into the text files
def main():
    #GAME LOOP LOGIC
   
    pygame.display.set_caption("Oc Fortune Cookie")
    
    fps = 60
    timer = pygame.time.Clock()

    running = True
    
    while running:
        screen.fill((255,128,114))
        timer.tick(fps)
        my_button = Button('Get a Fortune!', 120, screen_height//2, True)
        screen.blit(title,(150,30))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:
                if my_button.check_click():
                    create_fortune()
        pygame.display.flip()

    pygame.quit()
# Will need a text/csv file with the words to be used in the sentence structure. 

# Use the randrange method to fill the variables: adjective, species and attribute. With a corresponding example

def a_or_an(word):
    """Looks at the first letter in a word and judges whether or not to put a or an in front of it.
    
    :param word: The word to look at
    :type word: str
    
    :return: a, or an
    :rtype: str """
    if word[0].lower() in "aeiou":
        return f"an {word}"
    else:
        return f"a {word}"

def pick_random(words):
    return random.choice(words).strip()

def get_words_from(txt_file):
    """Reads a text file and returns a list of words from it

    :param txt_file: The name of the text file to get words from
    :type txt_file: str

    :return: A word from the chosen file
    :rtype: str
    """
    with open (txt_file) as wordfile:
        word_list = list(wordfile)
        picked_word = random.randrange(len(word_list))

    return pick_random(word_list)
# this uses the below function to pick from the finished list

def create_fortune():
    """Creates an image with the generated sentence printed onto it
    
    :param sentence: The sentence to be printed onto the image
    :type sentence: str
    
    :return: image file with printed wording
    :rtype: PIL.Image.Image"""
    #change str to image later

    #grabs words from respective files
    adj1= get_words_from("adjectives.txt")
    adj2= get_words_from("adjectives.txt")
    noun= get_words_from("nouns.txt")
    item= get_words_from("items.txt")


    #creates a white background
    bg_img =Image.new('RGBA',size=(1280,360),
                        color=(255,250,245,255))
    draw = ImageDraw.Draw(bg_img)
    
    #Emma Sophia(2009) font courtesy of Jason Nolan - dafont.com
    font = ImageFont.truetype("emmasophia.ttf", size = 20)

    #The sentence to be printed out
        #Create functionality to mix up the sentence structure and have a randrange picker for it??
    fortune_sentence=(f"You will draw {a_or_an(adj1)} {noun} with {a_or_an(adj2)} {item}")
    #must add text to the middle of the screen
    draw.text((200,bg_img.height//2),(fortune_sentence), font = font, fill = (255,128,114,255))
    bg_img.save("fortune.png")

    return bg_img.show()
    
#TODO: Create a pygame system that connects a button to create_fortune() logic such that when the user presses it, it activates.
#Initialize Logic

#Shut Down Logic

# create and print a simple sentence like print(f"You will draw: An {Adjective} {Species} {Occupation/Attribute})
if __name__ == "__main__":
    main()