"""
Joshua Damse (21260291)- JD
Ben Cholet (21254854)- BC
Brian Xu (21248850)- BX
Luke Dobson (21257224)- LD
Note: any comments without initials are from the original code
Note: any sections of code with the heading EDITED are created by us
Solitaire clone.
"""
#_____________________________LD comments below_____________________________
from pathlib import Path

import random

import arcade

# Screen title and size
SCREEN_WIDTH = 1444
# LD - This is creating a variable with a value of 1024 pixels that will alter be called to create the width of the game display
# LD - A pixel is the tiny boxes that you see when you look very closely...
# LD - ... at your monitor that make up images on the computer screen.
SCREEN_HEIGHT = 772
# LD - Same as for SCREEN_WIDTH, but for the height of the future display
SCREEN_TITLE = "SoLOOtaire"
# LD - Creates a variable that will later add a title to the game box

# Constants for sizing
CARD_SCALE = 0.6
# LD - This is making a variable that is a constant for the playing cards size so that their size can be easily edited
# How big are the cards?
CARD_WIDTH = 190 * CARD_SCALE
# LD - Like in SCREEN_WIDTH, but for the width of the card in pixels and multiplied by the constant for the size
CARD_HEIGHT = 240 * CARD_SCALE
# LD - Like in SCREEN_HEIGHT, but for the height of the card in pixels and multiplied by the constant for the size

# How big is the mat we'll place the card on?
MAT_PERCENT_OVERSIZE = 1.15
# LD - This is creating a variable that is used to scale the size of the background around the card. 
MAT_HEIGHT = int(CARD_HEIGHT * MAT_PERCENT_OVERSIZE)

MAT_WIDTH = int(CARD_WIDTH * MAT_PERCENT_OVERSIZE)


# How much space do we leave as a gap between the mats?
# Done as a percent of the mat size.
VERTICAL_MARGIN_PERCENT = 0.10
HORIZONTAL_MARGIN_PERCENT = 0.15

# The Y of the bottom row (2 piles)
BOTTOM_Y = MAT_HEIGHT / 2 + MAT_HEIGHT * VERTICAL_MARGIN_PERCENT

# The X of where to start putting things on the left side
START_X = MAT_WIDTH / 2 + MAT_WIDTH * HORIZONTAL_MARGIN_PERCENT

# The Y of the top row (4 piles)
TOP_Y = SCREEN_HEIGHT - MAT_HEIGHT / 2 - MAT_HEIGHT * VERTICAL_MARGIN_PERCENT

# The Y of the middle row (7 piles)
MIDDLE_Y = TOP_Y - MAT_HEIGHT - MAT_HEIGHT * VERTICAL_MARGIN_PERCENT

# How far apart each pile goes
X_SPACING = MAT_WIDTH + MAT_WIDTH * HORIZONTAL_MARGIN_PERCENT

# Card constants
CARD_VALUES = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
CARD_SUITS = ["Kamkar", "Vitelli", "Zim", "Cormier", "Hamilton", "Mahmoudi"]

# If we fan out cards stacked on each other, how far apart to fan them?
CARD_VERTICAL_OFFSET = CARD_HEIGHT * CARD_SCALE * 0.3

#EDITED
# Face down image
image_file_path= Path(__file__)
# JD- copy variable used for string manipulation
image_file_path_name= str(image_file_path)
# JD- remove the 'edited.py' part by using the .name function
# JD- .name returns the name of the file (edited.py)
image_file_path_name= image_file_path_name.replace(str(image_file_path.name), '')
FACE_DOWN_IMAGE = image_file_path_name + 'Cards\\back.png'

# Constants that represent "what pile is what" for the game
PILE_COUNT = 17
BOTTOM_FACE_DOWN_PILE = 0
BOTTOM_FACE_UP_PILE = 1
PLAY_PILE_1 = 2
PLAY_PILE_2 = 3
PLAY_PILE_3 = 4
PLAY_PILE_4 = 5
PLAY_PILE_5 = 6
PLAY_PILE_6 = 7
PLAY_PILE_7 = 8
PLAY_PILE_8 = 9
PLAY_PILE_9 = 10
TOP_PILE_1 = 11
TOP_PILE_2 = 12
TOP_PILE_3 = 13
TOP_PILE_4 = 14
TOP_PILE_5 = 15
TOP_PILE_6 = 16
top_stacks = [TOP_PILE_1, TOP_PILE_2, TOP_PILE_3, TOP_PILE_4, TOP_PILE_5, TOP_PILE_6]

class Card(arcade.Sprite):
    """Card sprite"""

    def __init__(self, suit, value, scale=1, is_joker = False):
        """Card constructor"""

        # Attributes for suit and value
        self.suit = suit
        self.value = value
        self.is_joker = is_joker
        # Image to use for the sprite when face up
        # EDITED
        # JD- finds the entire path, in this case it's
        # JD- C:\Users\joshu\OneDrive\CHE120\Final project\edited.py
        self.image_file_path= Path(__file__)
        # JD- copy variable used for string manipulation
        self.image_file_path_name= str(self.image_file_path)
        # JD- remove the 'edited.py' part by using the .name function
        # JD- .name returns the name of the file (edited.py)
        self.image_file_path_name= self.image_file_path_name.replace(str(self.image_file_path.name), '')
        # JD- an f before a string allows variables to be accessed using {}
        if self.is_joker:
            self.image_name = f"Cards\{self.suit}\\Joker.png"
        else:
            self.image_name= f"Cards\{self.suit}\{self.value}.png"
            
        # JD- concatenating the file name and the image name
        self.image_file_name= self.image_file_path_name + self.image_name
        self.is_face_up = False
        super().__init__(FACE_DOWN_IMAGE, scale)

        #EDITED
        #JD- setting the size of the cards
        self.width= CARD_WIDTH
        self.height= CARD_HEIGHT
      
    def face_down(self):
        """Turn card face-down"""
        self.texture = arcade.load_texture(FACE_DOWN_IMAGE)
        self.is_face_up = False

        #EDITED
        #JD- setting the size of the cards
        self.width= CARD_WIDTH
        self.height= CARD_HEIGHT
      
    def face_up(self):
        """Turn card face-up"""
        self.texture = arcade.load_texture(self.image_file_name)
        self.is_face_up = True

        #EDITED
        #JD- setting the size of the cards
        self.width= CARD_WIDTH
        self.height= CARD_HEIGHT

    @property
    def is_face_down(self):
        """Is this card face down?"""
        return not self.is_face_up

#_____________________________BC comments below_____________________________
class MyGame(arcade.Window):
    """Main application class."""
#BC - Sets up a series of properties for the game by creating a new object type, MyGame, using other parts from the imported arcade module...
    #... The following properties are for the cards specifically (and their tracking), and are ONLY for initilization...
    #... hence why they are all set to None.
    
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        #BC - Super() calls the code in the arcade module to maintain their use while using functions (like initializing the window above).
        
        # Sprite list with all the cards, no matter what pile they are in.
        #BC - reads the sprite image file for cards when initialized and assigns them to a list
        self.card_list: arcade.SpriteList | None = None
        
        self.joker_options: arcade.SpriteList | None = None
        
        self.wild_suit = None
        
        self.show_joker_selection = False
        
        #BC - sets background color for the mat using an arcade-based color picker
        self.background_color = arcade.color.AMAZON

        # List of cards we are dragging with the mouse
        #BC - sets up for having a list of cards under control of the mouse during runtime; initilaization
        self.held_cards = None

        # Original location of cards we are dragging with the mouse in case
        # they have to go back.
        #BC - Sets an original position of a pile of dragged cards as a coordinate in the game window
        self.held_cards_original_position = None

        # Sprite list with all the mats that cards lay on.
        #BC - creates a spritelist with the actual sections or areas cards lay on, again to check position and validity
        self.pile_mat_list = None

        # Create a list of lists, each holds a pile of cards.
        #BC - piles are lists of cards in an order; this sets up that functionality for later
        self.piles = None
        
        #EDITED
        # JD- new list used to track the green coloured suits
        self.GREEN_SUITS= ["Kamkar", "Vitelli", "Zim"]

        #BC - tracks "game completion" (all top stacks are full) - set as "false" at initialization
        self.game_completion = False
        self.game_completion_list = None
        
        
    def setup(self):
        """Set up the game here. Call this function to restart the game."""
        #BC - Later calls this function to do a board reset. Much easier than other methods; sets a bunch of values to empty...
        #...lists, among other things to undo the game board
        
        # List of cards we are dragging with the mouse
        #BC - sets up the previous self.held_cards function for gameplay; set to empty list
        self.held_cards = []

        # Original location of cards we are dragging with the mouse in case
        # they have to go back.
        #BC - again sets held cards' og position to an empty list for later modification
        self.held_cards_original_position = []

        # ---  Create the mats the cards go on.

        # Sprite list with all the mats that cards lay on.
        #BC - initializes the spritesheet for the card mats within the mat 
        self.pile_mat_list: arcade.SpriteList = arcade.SpriteList()

        # Create the mats for the bottom face down and face up piles
        #BC - Sets width, height, and color of the card slots using previously-determined values and the arcade color system...
        #... also sets location and appends the initilialization list with the pile_mat list...
        #... Repeats twice for a second card slot in the window
        pile = arcade.SpriteSolidColor(MAT_WIDTH, MAT_HEIGHT, arcade.csscolor.DARK_OLIVE_GREEN)
        pile.position = START_X, BOTTOM_Y
        self.pile_mat_list.append(pile)

        pile = arcade.SpriteSolidColor(MAT_WIDTH, MAT_HEIGHT, arcade.csscolor.DARK_OLIVE_GREEN)
        pile.position = START_X + X_SPACING, BOTTOM_Y
        self.pile_mat_list.append(pile)

        # Create the seven middle piles
        #BC - Uses a for loop w/in a range of 7 to repeat similar steps to those above for the seven normal slots...
        #... with different Y values and multiplicative spacing for X following the index of i
        for i in range(9):
            pile = arcade.SpriteSolidColor(MAT_WIDTH, MAT_HEIGHT, arcade.csscolor.DARK_OLIVE_GREEN)
            pile.position = START_X + i * X_SPACING, MIDDLE_Y
            self.pile_mat_list.append(pile)

        # Create the top "play" piles
        #BC - Again, follows similar steps to those above; instead uses the TOP_Y value
        for i in range(6):
            pile = arcade.SpriteSolidColor(MAT_WIDTH, MAT_HEIGHT, arcade.csscolor.DARK_OLIVE_GREEN)
            pile.position = START_X + i * X_SPACING, TOP_Y
            self.pile_mat_list.append(pile)

        # --- Create, shuffle, and deal the cards

        # Sprite list with all the cards, no matter what pile they are in.
        #BC - Retrieves the card sprites
        self.card_list = arcade.SpriteList()
        
        self.joker_options = arcade.SpriteList()
        # Create every card
        #BC - For loop retrieving each suit in the suits list; for loop again for values in the values list...
        #... sets each card using the Card() function (which calls the sprite finder) and sets its location to the start pile...
        #... and adds it to the card list for each value and suit
        for card_suit in CARD_SUITS:
            for card_value in CARD_VALUES:
                card = Card(card_suit, card_value, CARD_SCALE)
                card.position = START_X, BOTTOM_Y
                self.card_list.append(card)
        
        for card_suit in CARD_SUITS:
            joker = Card(card_suit, 0, CARD_SCALE, True)
            joker.face_up()
            self.joker_options.append(joker)
        joker_spacing = 120
        start_joker_x = self.width / 2 - 300
        start_joker_y = self. height / 2 + 30
        
        for i, joker in enumerate(self.joker_options):
            joker.center_x = start_joker_x + (i * joker_spacing)
            joker.center_y = start_joker_y
        # Shuffle the cards
        #BC - randomly assigns positions in the card list to each card found in the above function using for loops...
        #... and a random varable maker using the length of the card list as its range; switches positions of each card given a position...
        #... for however long the list of cards is
        for pos1 in range(len(self.card_list)):
            pos2 = random.randrange(len(self.card_list))
            self.card_list.swap(pos1, pos2)

        # Create a list of lists, each holds a pile of cards.
        #BC - As described, uses piles method to make a list of every list and every entry of the pile count******
        self.piles = [[] for _ in range(PILE_COUNT)]

        # Put all the cards in the bottom face-down pile
        #BC - Sets all of the card to their face down state, appends them to the face down pile, repeats for every card in the list
        for card in self.card_list:
            self.piles[BOTTOM_FACE_DOWN_PILE].append(card)

        # - Pull from that pile into the middle piles, all face-down
        # Loop for each pile
        for pile_no in range(PLAY_PILE_1, PLAY_PILE_9 + 1):
            # Deal proper number of cards for that pile
            for j in range(pile_no - PLAY_PILE_1 + 1):
                # Pop the card off the deck we are dealing from
                card = self.piles[BOTTOM_FACE_DOWN_PILE].pop()
                # Put in the proper pile
                self.piles[pile_no].append(card)
                # Move card to same position as pile we just put it in
                card.position = self.pile_mat_list[pile_no].position 
                # Put on top in draw order
                self.pull_to_top(card)

        # Flip up the top cards
        #BC - Only flips
        for i in range(PLAY_PILE_1, PLAY_PILE_9 + 1):
            self.piles[i][-1].face_up()

        self.show_joker_selection = True
        
        self.game_completion = False
        self.game_completion_list = []
        
#_____________________________JD comments below_____________________________
    def on_draw(self):
        """Render the screen.
            JD- No input (self is needed to create class functions; it's not a variable)
            JD- No return statement, only used to create graphics
        """
        # Clear the screen
        self.clear()

        # Draw the mats the cards go on to
        # JD- from the pile_mat_list list, the draw function 
        # JD- is used to render the stored information visually
        self.pile_mat_list.draw()

        # Draw the cards
        # JD- just like for the mats, the cards are drawn from their list
        self.card_list.draw()
        
        #Initial "joker selection" menu below:
        if self.show_joker_selection:
            arcade.draw_rect_filled(
                arcade.XYWH(
                    self.width / 2,
                    self.height / 2,
                    self.width,
                    self. height),
                (0, 0, 0, 150))
            arcade.draw_rect_filled(
                arcade.XYWH(
                    self.width / 2,
                    self.height / 2,
                    800,
                    350), 
                arcade.color.WHITE
                )
            arcade.draw_text(
                "Please Select a Suit to Be Wild, or Select None.",
                self.width / 2,
                self.height / 2 + 120,
                arcade.color.PURPLE,
                24,
                anchor_x = "center")
            self.joker_options.draw()
            arcade.draw_rect_filled(
                arcade.XYWH(
                    self.width / 2,
                    self.height / 2 - 100,
                    120,
                    50),
                arcade.color.DARK_RED)
            arcade.draw_text(
                "None",
                self.width / 2,
                self.height / 2 - 108,
                arcade.color.WHITE,
                24,
                anchor_x = "center")
            
        if self.game_completion:
                arcade.draw_rect_filled(
                    arcade.XYWH(
                        self.width / 2,
                        self.height / 2,
                        self.width,
                        self. height),
                    (0, 0, 0, 150))
                arcade.draw_rect_filled(
                    arcade.XYWH(
                        self.width / 2,
                        self.height / 2,
                        800,
                        350), 
                    arcade.color.WHITE
                    )
                arcade.draw_text(
                    "You Won!! \n Press R to Continue",
                    self.width / 2,
                    self.height / 2,
                    arcade.color.PURPLE,
                    24,
                    anchor_x = "center")
    
            
    def pull_to_top(self, card: arcade.Sprite):
        """Pull card to top of rendering order (last to render,looks on-top)
            JD- inputs: card is a card sprite; the use of a colon followed
            JD-          by arcade.Sprite is a type hint that can be used to
            JD-          validate if card is of the Sprite type
           
            JD- No return statement
        """

        # Remove, and append to the end
        self.card_list.remove(card)
        self.card_list.append(card)

    def on_key_press(self, symbol: int, modifiers: int):
        """User presses key
            JD- inputs: symbol is the key that was pressed
            JD-         modifiers is a special character that can be 
            JD-         pressed alongside symbol to get a new result (i.e shift, ctrl)
            JD-         symbol and modifier both have int type hints
            
            JD-         No return statement
        """
        if symbol == arcade.key.R:
            # Restart
            self.setup()

    def on_mouse_press(self, x, y, button, key_modifiers):
        """Called when the user presses a mouse button.
            JD- Inputs: x and y are the coordinates of where you clicked
            JD-         button and key_modifiers are parameters that are 
            JD-         automatically assigned by Arcade
            JD-         button is which mouse button you pressed (left, right, middle)
            JD-         key_modifiers are any keys that used during the clicked that could
            JD-         modify the input (i.e shift, alt, ctrl)

            JD- No return statement, only used to track where the mouse was pressed
            JD- and what could be the outcome of that click
        """

        # Get list of cards we've clicked on
        # JD- get_sprites_at_point is a built-in function from the arcade class
        # JD- it returns a list of sprites at a given point
        # JD- in this case, the point is where the mouse was clicked and the sprites 
        # JD- are the cards at that point stacked on top of each other
        if self.show_joker_selection:
            if (self.width / 2 - 60 <= x <= self.width / 2 + 60 and 
            self.height / 2 - 125 <= y <= self.height / 2 - 75):
                self.wild_suit = None
                self.show_joker_selection = False
                return
            clicked = arcade.get_sprites_at_point(
                (x, y),
                self.joker_options)
            if clicked:
                self.wild_suit = clicked[0].suit
                self.show_joker_selection = False
            return
        cards = arcade.get_sprites_at_point((x, y), self.card_list)

        # Have we clicked on a card?
        # JD- since get_sprites_at_point returns a list, if the length of
        # JD- the list is less than zero, there were no sprites where the 
        # JD- user clicked
        if len(cards) > 0:
            # Might be a stack of cards, get the top one
            # JD- the top one is the card at the last index, hence the -1 call
            primary_card = cards[-1]

            #JD- assert isinstance is used to verify if primary_card is in the Card class
            assert isinstance(primary_card, Card)

            # Figure out what pile the card is in
            #JD- get_pile_for_card is a built-in Arcade function that works
            #JD- similarly to the .index() function (returns index of item in list)
            pile_index = self.get_pile_for_card(primary_card)

            self.held_cards_original_pile = pile_index
            # Are we clicking on the bottom deck, to flip three cards?
            # JD- clicking on any deck other than the bottom deck picks
            # JD- up whatever card was clicked
            if pile_index == BOTTOM_FACE_DOWN_PILE:
                #EDITED
                # JD- originally fliped three cards, now flips one
                for i in range(1):
                    # If we ran out of cards, stop
                    if len(self.piles[BOTTOM_FACE_DOWN_PILE]) == 0:
                        break
                    # Get top card
                    card = self.piles[BOTTOM_FACE_DOWN_PILE][-1]
                    
                    # Flip face up
                    card.face_up()
                    
                    # Move card position to bottom-right face up pile
                    # JD- setting the position of the card to be equal to the
                    # JD- position of the mat using the .position function will
                    # JD- appropriately move the card
                    card.position = self.pile_mat_list[BOTTOM_FACE_UP_PILE].position
                    
                    # Remove card from face down pile
                    self.piles[BOTTOM_FACE_DOWN_PILE].remove(card)
                    
                    # Move card to face up list
                    self.piles[BOTTOM_FACE_UP_PILE].append(card)
                    
                    # Put on top draw-order wise
                    self.pull_to_top(card)

            elif primary_card.is_face_down:
                # Is the card face down? In one of those middle 7 piles? Then flip up
                # JD- the first if statement explicitely checked the bottom left pile
                # JD- the only other piles that could have face down cards are the middle
                # JD- seven piles
                primary_card.face_up()
            else:
                # All other cases, grab the face-up card we are clicking on
                # JD- If the card isn't face down, it must either be face up in the 
                # JD- middle seven piles or in the bottom left face up pile

                # JD- self.held_cards was defined in the __init__
                # JD- function at the start of the code to be None
                # JD- it's used as a temporary storage point for held cards
                self.held_cards = [primary_card]
                
                # Save the position
                # JD- if the user drags the card to a position it can't be placed
                # JD- it will be returned to its original position
                self.held_cards_original_position = [self.held_cards[0].position]
                
                # Put on top in drawing order
                self.pull_to_top(self.held_cards[0])

                # Is this a stack of cards? If so, grab the other cards too
                # JD- grabs every card in a higher index (a.k.a above it)
                # JD- no if statement required, if there's only one card
                # JD- the for loop won't run because the upper bound is 
                # JD- the length of the pile
                card_index = self.piles[pile_index].index(primary_card)
                for i in range(card_index + 1, len(self.piles[pile_index])):
                    card = self.piles[pile_index][i]

                    # JD- any additional cards are added to the hand
                    self.held_cards.append(card)
                    
                    # JD- all the cards original positions are stored in case 
                    # JD- dropped at an illegal position
                    self.held_cards_original_position.append(card.position)

                    # JD- the original stack order of the cards must be maintained
                    # JD- as the loop goes on, the top card keeps getting replaced
                    # JD- eventually resulting in the same original order
                    self.pull_to_top(card)

        else:
            # Click on a mat instead of a card?
            mats = arcade.get_sprites_at_point((x, y), self.pile_mat_list)

            # JD- if the length of mats isn't zero, there were sprites
            # JD- at the area where the user clicked
            if len(mats) > 0:
                mat = mats[0]
                mat_index = self.pile_mat_list.index(mat)

                # Is it our turned over flip mat? and no cards on it?
                # JD- different from the first length check we did above
                # JD- since it's checking the collection at the first index
                # JD- of mats (mat), not mats itself
                if (
                    mat_index == BOTTOM_FACE_DOWN_PILE
                    and len(self.piles[BOTTOM_FACE_DOWN_PILE]) == 0
                ):
                    # Flip the deck back over so we can restart
                    # JD- if the user runs out of cards, the cards
                    # JD- in the face up bottom left mat can be  
                    # JD- flipped into the face down bottom left mat
                    temp_list = self.piles[BOTTOM_FACE_UP_PILE].copy()

                    # JD- the list is reversed using the reversed function so that 
                    # JD- the original order of the cards is maintained
                    for card in reversed(temp_list):
                        card.face_down()
                        self.piles[BOTTOM_FACE_UP_PILE].remove(card)
                        self.piles[BOTTOM_FACE_DOWN_PILE].append(card)
                        card.position = self.pile_mat_list[BOTTOM_FACE_DOWN_PILE].position

    def check_completion(self):
        self.complete_list = []
        for i in top_stacks:
            if len(self.piles[i]) == 13:
                self.complete_list.append(True)
            elif len(self.piles[i]) != 13:
                self.complete_list.append(False)
        
        if self.complete_list == [True, True, True, True, True, True]:
            self.game_completion = True
        else:
            self.game_completion = False
            
    
        
#_____________________________BX comments below_____________________________
    #function searches for target card through a collection of piles and removes it-BX
    def remove_card_from_pile(self, card):
        """Remove card from whatever pile it was in."""
        for pile in self.piles:
            if card in pile:
                pile.remove(card)
                break
    #if the self.piles contains the target card, it returns the index, if not, it returns none-BX
    def get_pile_for_card(self, card):
        """What pile is this card in?"""
        for index, pile in enumerate(self.piles):
            if card in pile:
                return index
    #The function deletes a card from its current location, and moves it to another pile-BX
    def move_card_to_new_pile(self, card, pile_index):
        """Move the card to a new pile"""
        self.remove_card_from_pile(card)
        self.piles[pile_index].append(card)
    
    #this very large function basiclaly gives the user mouse controls which works by seeking if the cursor sprite and the pile sprites collide-BX
    def on_mouse_release(self, x: float, y: float, button: int, modifiers: int):
        """Called when the user presses a mouse button."""

        # If we don't have any cards, who cares
        if len(self.held_cards) == 0:
            return

        # Find the closest pile, in case we are in contact with more than one
        pile, distance = arcade.get_closest_sprite(self.held_cards[0], self.pile_mat_list)
        reset_position = True

        # See if we are in contact with the closest pile
        if arcade.check_for_collision(self.held_cards[0], pile):
            # What pile is it?
            pile_index = self.pile_mat_list.index(pile)

            #  Is it the same pile we came from?
            if pile_index == self.get_pile_for_card(self.held_cards[0]):
                # If so, who cares. We'll just reset our position.
                pass

            # Is it on a middle play pile?
            elif PLAY_PILE_1 <= pile_index <= PLAY_PILE_9:
                # Are there already cards there?
                if len(self.piles[pile_index]) > 0:
                    # Move cards to proper position
                    top_card = self.piles[pile_index][-1]
                    for i, dropped_card in enumerate(self.held_cards):
                        dropped_card.position = (
                            top_card.center_x,
                            top_card.center_y - CARD_VERTICAL_OFFSET * (i + 1),
                        )

                    #EDITED
                    #JD- conditional that doesn't allow cards to be dropped on an ace
                    if top_card.value == 'A':
                        reset_position= True
                    elif(self.wild_suit is not None and 
                         (self.held_cards[0].suit == self.wild_suit or
                          top_card.suit == self.wild_suit)):
                        if CARD_VALUES.index(self.held_cards[0].value) != (CARD_VALUES.index(top_card.value) - 1):
                            reset_position= True
                        else:
                            reset_position = False
                    
                    else:
                    #JD- a green card cannot be placed on a green card
                        if self.held_cards[0].suit in self.GREEN_SUITS and top_card.suit in self.GREEN_SUITS:
                            reset_position= True
                        #JD- a red card cannot be placed on a red card
                        elif self.held_cards[0].suit not in self.GREEN_SUITS and top_card.suit not in self.GREEN_SUITS:
                            reset_position= True
                        #JD- cards must be placed in descending order in the middle piles (king to ace)
                        elif CARD_VALUES.index(self.held_cards[0].value) != (CARD_VALUES.index(top_card.value) - 1):
                            reset_position= True
                        else:
                            reset_position= False
                else:
                    # Are there no cards in the middle play pile?
                    for i, dropped_card in enumerate(self.held_cards):
                        # Move cards to proper position
                        dropped_card.position = (
                            pile.center_x,
                            pile.center_y - CARD_VERTICAL_OFFSET * i,
                        )
                        #EDITED
                        # Success, don't reset position of cards
                        # JD- if there are no cards in the middle play pile, a card can always be placed there
                        reset_position = False
                if not reset_position:
                    for card in self.held_cards:
                        # Cards are in the right position, but we need to move them to the right list
                        self.move_card_to_new_pile(card, pile_index)

            # Release on top play pile? And only one card held?
            elif TOP_PILE_1 <= pile_index <= TOP_PILE_6 and len(self.held_cards) == 1:
                #EDITED
                reset_position = False
                #JD- if the top pile isn't empty, there are certain conditions that a card
                #JD- needs to meet in order to be placed down
                if len(self.piles[pile_index]) != 0:
                    #JD- for top piles, cards must be placed in ascending order (ace to king)
                    if CARD_VALUES.index(self.held_cards[0].value) != (CARD_VALUES.index(self.piles[pile_index][-1].value) + 1):
                        reset_position= True
                      
                    #JD- cards must be of the same suit to be placed in the top piles
                    if self.held_cards[0].suit != self.piles[pile_index][-1].suit:
                        reset_position= True
                    
                    #JD- conditional that doesn't allow cards to be dropped on an king
                    if self.piles[pile_index][-1].suit == "K":
                        reset_position= True
                      
                #JD- if the top pile is empty, only an ace can be placed
                elif len(self.piles[pile_index]) == 0:
                    if self.held_cards[0].value != 'A':
                        reset_position= True

                #JD- if reset_position is false, the card can be placed in that pile
                if not reset_position:
                    # Move position of card to pile
                    self.held_cards[0].position = pile.position
                    # Move card to card list
                    for card in self.held_cards:
                        self.move_card_to_new_pile(card, pile_index)
                
                self.check_completion()
        
        #JD- if reset_position is true, the card cannot be placed in that pile
        if reset_position:
            # Where-ever we were dropped, it wasn't valid. Reset the each card's position
            # to its original spot.
            for i, card in enumerate(self.held_cards):
                #EDITED
                original_position= self.held_cards_original_position[i]

                self.move_card_to_new_pile(card, self.held_cards_original_pile)
                card.position = original_position

        # We are no longer holding cards
        self.held_cards = []
        
    #this function allows the user to move their mouse cursor by storing the position values of the cursor as floats, and moving card sprites with the cursor if they are being held-BX
    def on_mouse_motion(self, x: float, y: float, dx: float, dy: float):
        """User moves mouse"""

        # If we are holding cards, move them with the mouse
        for card in self.held_cards:
            card.center_x += dx
            card.center_y += dy
            
#standard main check that causes the game to run if it is being directly executed-BX
def main():
    """Main function"""
    window = MyGame()
    window.setup()
    arcade.run()

#direct boolean logic that allows main to be executed if the game is being run directly as code instead of as an imported module-BX
if __name__ == "__main__":
    main()
