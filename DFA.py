from random import randint
import pygame
from threading import Thread
import time

running = True

class StateNotFoundError(Exception):
    def __init__(self, *args):
        super().__init__(*args)

class DFA:
    """Deterministic finite automaton (DFA) implementation.

    Attributes:
        transitions (dict[str, dict[str, str]]): State transition table of form
            {state: {symbol: next_state}}.
        initialState (str): Name of the start state.
        state (str): Current active state during input processing.
        finalStates (list[str]): Accepting states.
        string (str): Input symbol sequence that led to the current state.
    """
    def __init__(self, transitions:dict[str, dict[str, str]], initialState:str, finalStates:list[str]):
        """Create a DFA and validate that initial and final states exist."""
        self.transitions = transitions

        # Validate initial state presence
        if initialState not in self.transitions.keys():
            raise StateNotFoundError("Initial state not found in transitions")
        
        # Validate final state presence
        for finalState in finalStates:
            if finalState not in self.transitions.keys():
                raise StateNotFoundError("Final state not found in transitions")
        
        self.state = initialState
        self.initialState = initialState
        self.finalStates = finalStates

        # Tracks the consumed input sequence as a string
        self.string = ""

    def clearString(self):
        """Reset DFA state and consumed input buffer to initial conditions."""
        self.string = ""  
        self.state = self.initialState

    def input(self, symbol:str):
        """Process an input symbol and transition to the next state.

        Checks if the symbol is valid for the current state, updates the state,
        appends the symbol to the input string, and checks if the new state is accepting.

        Args:
            symbol (str): The input symbol to process.

        Returns:
            tuple: (bool, str) where bool indicates if current state is accepting,
                   and str is the accepted input sequence if accepting, else empty.

        Raises:
            StateNotFoundError: If no transition exists for the symbol in current state.
        """
        if symbol not in self.transitions[self.state]:
            raise StateNotFoundError(f"Transition is not defined for {self.state} with input symbol \"{symbol}\"")
        
        print("Input received:", symbol)

        self.state = self.transitions[self.state][symbol]
        self.string += symbol

        if self.state in self.finalStates:
            return (True, self.string)
        
        return (False, "")

class Display:
    """Pygame-based display for visualizing the traffic light DFA state.

    Attributes:
        width (int): Width of the display window.
        height (int): Height of the display window.
        trafficLight (DFA): The DFA instance to visualize.
        screen: Pygame screen object.
        stateMapping (dict): Maps DFA states to RGB color tuples.
    """
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    YELLOW = (255, 255, 0)
    WHITE = (255, 255, 255)

    def __init__(self, width:int, height:int, trafficLight:DFA):
        """Initialize the display with given dimensions and DFA reference."""
        self.width = width
        self.height = height
        self.trafficLight = trafficLight

        pygame.init()

        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Traffic Lights")

        self.stateMapping = {
            "R": Display.RED,
            "G": Display.GREEN,
            "Y": Display.YELLOW
        }

    def step(self):
        """Update the display to show the current DFA state as a colored circle."""
        self.screen.fill(Display.WHITE)
        pygame.draw.circle(self.screen, self.stateMapping[self.trafficLight.state], (self.width/2, self.height/2), 100)
        pygame.display.flip()
    
def handleDisplay(display:Display):
    """Run the display loop in a separate thread to handle Pygame events and updates.

    Args:
        display (Display): The Display instance to manage.
    """
    while running:
        for event in pygame.event.get():
            if event == pygame.QUIT:
                pygame.quit()
                exit()
        display.step()


if __name__ == "__main__":
    transitions = {
        "R": {
            "T_G": "E",
            "T_R": "G",
            "T_Y": "E" 
        },
        "G": {
            "T_G": "Y",
            "T_R": "E",
            "T_Y": "E"
        },
        "Y": {
            "T_G": "E",
            "T_R": "E",
            "T_Y": "R" 
        },
        "E": {
            "T_G": "E",
            "T_R": "E",
            "T_Y": "E"
        }
    }

    finalStates = ["R", "G", "Y"]

    trafficLight = DFA(transitions, "R", finalStates)
    display = Display(600, 600, trafficLight)

    displayThread = Thread(None, handleDisplay, args=(display,))
    displayThread.start()

    inputs = ["T_R", "T_G", "T_Y"]
    delays = [3, 5, 2]
    i = 0
    while True:
        time.sleep(delays[i])
        if i == 0:
            trafficLight.clearString()

        offset = 1 if randint(1, 25) == 1 else 0 
        # there is a 1/25 chance that the input we give is wrong 
        
        status, output = trafficLight.input(inputs[(i + offset) % 3])

        if not status:
            print("Trap state")
            running = False
            break

        print("[Accepted Input]", output, "[Current State]", trafficLight.state) 

        i = (i+1) % 3
        # to rotate between valid inputs