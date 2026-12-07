from drafter import *
from dataclasses import dataclass
from bakery import assert_equal
#--WEBSITE INFORMATION--
set_website_title("Tournament Organizer")
set_site_information(
    author="Kameron Pitts",
    description="Organizer matchups within events or competitions with this tournament organizer",
    sources="Thanks to the Drafter docs.",
    planning=["plan.pdf", "design.pdf"],
    links=["https://github.com/your-username/your-repository"]
)
hide_debug_information()
set_website_framed(False)


#--DATACLASSES--    
@dataclass
class Player:
    name: str
    placement: str

@dataclass
class Matchup:
    player_1: str
    player_2: str
    winner: str

@dataclass
class State:
    title: str
    slots: int
    players: list[str]
    note: str
    matchups: list[Matchup]

#--VARIABLES--
#player_list = []
#player_count = 0

#--FUNCTIONS--
def list_players(Players: list[str]) -> str:
    players_string = ""
    for player in Players:
        players_string += player + ', '
        
    return players_string    

#--ROUTES/PAGES--
@route
def index(state: State) -> Page:
    return Page(state, [
        Header("Tournament Bracket Organizer"),
        "Enter tournament title:",
        TextBox("title",state.title),
        '\n',
        "Enter player:",
        TextBox("player"),
        Button("+","add_player_btn"), Button("-", "subtract_player_btn"),
        '\n',
        "Added players: ", list_players(state.players),'\n',
        Button("Create Bracket","organizing_bracket"),
        str(state.note), '\n',
        str(state.slots)
        ])

@route
def add_player_btn(state: State, player: str) -> Page:
    if not state.slots >= 8:
        if not len(player) == 0:
            state.players.append(player)
            state.slots += 1 
        #player_count += 1
    return index(state)

@route
def subtract_player_btn(state: State) -> Page:
    if not state.players == []:
        state.players.pop()
        state.slots -= 1
        #player_count -= 1
        #if 
    return index(state)        

@route
def organizing_bracket(state: State) -> Page:
    #note = create_bracket_note
    if state.slots < 3:
        state.note = "You need at least 3 players registered."
        return index(state)
    else:
        state.matchups = create_matchups(state.players)
        return Bracket(state)

@route
def Bracket(state: State) -> Page:
    brackets = [
        Header(state.title), '\n',
        Header("Tournament bracket", 2), '\n',
        #for match in state.matchups:
        #[brackets.append(s)],
        
        ]
    
    for n, match in enumerate(state.matchups):
        n += 1
        brackets.append(Header("Matchup " + str(n) + '\n', 3))
        if match.player_2 == "":
            brackets.append(match.player_1 + " VS " + 'BYE' + '\n')
        else:
            brackets.append(match.player_1 + " VS " + match.player_2 + '\n')
            
        brackets.append("Winner: " + match.winner + '\n')
        #brackets.append(match.player_2)
    
    return Page(state, brackets)

@route
def current_battle(state: State, winner: str, matchup: int) -> Page:
    '''
    Arg: state
    winner = player who won
    matchup = the current matchup (through the enumerate number)
    '''
    
    return Bracket(state)

def matching_up_players(Player_list: list[str]) -> Matchup:
    first_player = ""
    second_player = ""
    
    winner = "undecided"
    
    if Player_list != []:
        first_player = Player_list[0]
        if len(Player_list) >= 2:
            second_player = Player_list[1]
            Player_list.pop(1)
        Player_list.pop(0)
    
    if second_player == "":
        winner = first_player
    
    return Matchup(first_player, second_player, winner)

def create_matchups(Player_list: list[str]) -> list[Matchup]:
    matchups = []
    players_left = Player_list.copy()
    
    while len(players_left) > 0:
        match = matching_up_players(players_left)
        matchups.append(match)
        
    return matchups

start_server(State("Tournament",0,[],"",[]))

assert_equal(
    create_matchups(["Just1n", "Maxin3", "Guy"]),
    [
        Matchup("Just1n", "Maxin3", "undecided"),
        Matchup("Guy", "", "undecided")
        ]
    )
