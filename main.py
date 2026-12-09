# imports
import os
import sys
import time
import random

# Typing Effects
def clearTerminal():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
clearTerminal()
def typing(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def slowingtext(text):
    typing(text, delay=0.01)

def pause(seconds = 1.5):
    time.sleep(seconds)

# Global variables (Soph)
'''
>> How each one works
- Money
Total amount of money, enough said
- Event chance
how likely a special event is too happen from
1 to 100, the higher the number for a specific 
event the more likely it is to occur
- Tax
Varies depending on the amount of money and 
investors they have, the tax for the next week
is 15% of the final amount of money the player
has by the end of the current week, however
each additional investor decreases it by 2%
- Revenue
How much money the player makes each weak, 
adds 250$ every week plus an additional 5%
of that for every employee (employee stat is
player controlled for the most part)
- Reputation
Varies depending on the players performance,
works on a scale of 1-10. Reputation impacts
all events, higher reputation will increase
the chance for positive events while a lower
reputation makes negative events more likely
'''
Money = 100
Event_chance = 0
Tax = 0
Reputation = 5
Investors = 0
Revenue = 250
POS_events = [
    "Popularity increase (+ 2 rep)", 
    "Revenue increase (+ 25 Revenue)", 
    "More investors (+4 investors)", 
    "Less tax (- .03 tax)"
]

NUE_events = [
    "No Popularity increase (+ 0 rep)", 
    "No Renvenue increase (+ 0 Revenue)", 
    "Same amount of investors (+0 investors)", 
    "Same tax (-0 tax)"
]

NEG_events = [
    "Lost popularity ()", 
    "Revenue decrease", 
    "Lost investors", 
    "More tax"
]

SPEC_events = [
    "Collaboration with another company (+15%, revenue)", 
    "Got into controversy (-3 reputation)", 
    "Spider found in server room (we aint going in there)",
    "Taco tusday! (+5 motivation :>)",
    "Became an internet legend (+999 aura and +6 reputation)",
    "Employees went on strike (-15%, revenue and -3 reputation)",
]

Events = {
    "Positive events" : POS_events,
    "Nuetral events" : NUE_events,
    "Negative Events" : NEG_events,
    "Special events" : SPEC_events
}

weeks_left = 4
Endings = ["Talk of the town", "Infamous mark", "Bankrupt"]

# Start/Describe story to user (Soph)
slowingtext("<-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•>")
slowingtext("Welcome sir! You are the new CEO of Generic.CO, and we \n"
"need your help to keep both our STOCKS and REPUTATION up! \n"
"During your time as CEO, you'll need to maintain many things \n" 
"alongside the previously mentioned stocks and reputation, these \n" 
"include TAX and EVENTS. TAX is something you must pay by the \n"
"end of the week, EVENTS are things that happen after the week \n"
"is finished and these events can either have positive, nuetral, \n"
"or negative effects depending on your performancing during the week")
slowingtext("<-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•-•>")
print()
slowingtext("-◈-◈-◈-◈-◈-◈-◈ START ◈-◈-◈-◈-◈-◈-◈-")
slowingtext("Info:")
slowingtext(f" Weeks left: {weeks_left}")
slowingtext(f" Current tax: {Tax}")
# Player options
'''
day = 5
while day != 0:
    print
'''

# outcomes
slowingtext("The day drawls on as everyone works in the office. The people are okay but never the less work on and on. \n The taxes are alright, the managers are trying to make schedules and the company runs smoothly with the workers. \n Opportunities can be presented at any moment.")
choice = input("Enter an option: A - Boss is NOT verity (-200 revenue, +.9 tax -2 investors) B - The workplace has a party (+160 revenue, -.7 tax, +4 investors) ")
if choice == "A":
    slowingtext("The boss gives you MORE work?! You get handed a lot of documents to fill out.")
    Revenue -= 200
    Tax += .9 
    Investors += 2
    weeks_left -= 1
    slowingtext("Info:")
    slowingtext(f"Revenue: {Revenue}")
    slowingtext(f"Reputation: {Reputation}")
    slowingtext(f"Investors: {Investors}")
    slowingtext(f" Weeks left: {weeks_left}")
    slowingtext(f" Current tax: {Tax}")
if choice == "B":
    slowingtext("The workplace throws a party! Everyone enjoys the party!")
    Revenue+= 160
    Tax-= .7
    Investors+= 4
    weeks_left -= 1
    slowingtext("there is a snow storm happening in albania and some workers aren't able to come to fight a lion in the streets and there are also many sea animals swimming on the buildings and they are the ones that make a tsunami with their face and a golden doodle dog is flying in the sky like superman, the country is going to the grocery store to buy stuff from the grocery store, and one lady is buying a steak and it is the wrong steak so timmy the bagger asks 'your going to have to find out what the price of the steak is.' now during that moment sebastian maniscalco is in the line of the grocery store and he was helping the other people because at 3am, he memorizes the stuff people buy , meaning that he is there the whole night until it becomes 12pm so he gets slapped in the neck by a kid and the parents are right across from him and the parents start laughing at him and it was so insane because if he did that as a kid in a resturant he would be removed from the resturant, he would have a talking to outside and would return to the table a brand new kid. One time My brother was doing a stand-up comedy show and my father heard that and he didn't say you know im proud of you or im so happy for you, he said where are these people gonna park? and he went to the show and then, after the show we went to baskin robbins for a scoop, got behind a woman that's got a sample, she's like 'excuse me hi, can I try the vanilla?' vanilla? where the heck have you been? Isn't anybody embarrassed anymore? is there any embarrasment? I mean one time me and my brother went to vegas, and we rented out a room and we went back outside and we saw this group of people okay, one guy brought an igloo cooler and a 'George Foreman Grill,' what are you gonna do, grill chicken in the room? and vegas used a pretty nice place back in the day, I mean Frank Sinatra used to come wearing a tuxedo, cuff links, and you brought chicken thighs? aren't you embarrassed ")
# events


# End story/results (Soph)
if weeks_left == 0:
    if Money >= 1500 and Reputation >= 7:
        slowingtext("<-♦-♦-♦-♦-♦-♦ Talk of the town ♦-♦-♦-♦-♦-♦-> \n"
        "You successfully kept both money and reputation \n"
        "in check! Good job :)")
    if Money == 0:
        slowingtext("-◈-◈-◈-◈-◈ Bankrupt ◈-◈-◈-◈-◈- \n"
        "What were you doing, selling literal trash!? \n"
        "YOU'RE FIRED!")
    if Reputation <= 7:
        slowingtext("-◈-◈-◈-◈-◈ Infamous mark ◈-◈-◈-◈-◈- \n" \
        "You've doomed us all")
