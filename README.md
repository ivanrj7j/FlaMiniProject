# Finite Automata Mini Project: Traffic Light System

**Student Name:** Ivan Raphel Jaison  
**Class:** S4 AIML  
**Roll Number:** 36  

## Project Description

This mini project models a socially relevant system—a traffic light controller—using a Finite State Machine (FSM) implemented as a Deterministic Finite Automaton (DFA). The system simulates the operation of traffic lights with states representing Red (R), Green (G), Yellow (Y), and an Error state (E) to handle invalid transitions or user mistakes.

The focus is on error states: how the system handles situations where an invalid input is provided, such as a malfunctioning sensor or incorrect timing. When an error occurs, the DFA transitions to the Error state (E), which acts as a trap state, preventing further valid operations until reset. This demonstrates robust error handling in FSM design for real-world applications.

# Demo
![Terminal](screenshots/terminal.png)
![Window](screenshots/window.png)

## FSM Model

### States
- **R (Red)**: Initial state, signals stop.
- **G (Green)**: Signals go.
- **Y (Yellow)**: Signals caution.
- **E (Error)**: Trap state for invalid inputs.

### Transitions
- From R: T_R → G, T_G → E (invalid), T_Y → E (invalid)
- From G: T_G → Y, T_R → E, T_Y → E
- From Y: T_Y → R, T_G → E, T_R → E
- From E: Any input → E (stays in error)

### Inputs
- T_R: Timer for Red
- T_G: Timer for Green
- T_Y: Timer for Yellow

### Accepting States
- R, G, Y (valid operational states)

## Error Handling
The system includes an Error state (E) to model how the FSM handles mistakes or invalid inputs. If an unexpected transition occurs (e.g., trying to go from Red to Yellow directly), the DFA enters the Error state and remains there, simulating a system failure that requires manual reset. This highlights the importance of error states in FSM for safety-critical systems like traffic lights.

## Setup Guide

### Prerequisites
- Python 3.7 or higher
- Pygame library for visualization

### Installation
1. Clone or download the project files.
2. Install dependencies:
   ```
   pip install pygame
   ```

### Running the Project
1. Navigate to the project directory.
2. Run the script:
   ```
   python DFA.py
   ```
3. The program will simulate the traffic light DFA with random inputs (including occasional errors).
4. A Pygame window will display the current light color.
5. Close the window to exit.

### Code Structure
- `DFA.py`: Contains the DFA class, Display class, and main simulation logic.
- `README.md`: This documentation file.

This project demonstrates the application of finite automata in modeling real-world systems with emphasis on error handling.
