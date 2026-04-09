# Binary Search Detective 

## What this project does
This is a simple Python app that demonstrates how the Binary Search algorithm works step by step.

The app:
- Generates a sorted list of numbers
- Lets the user enter a number to search
- Shows each step of the search process
- Tells whether the number was found or not

## Why I chose this algorithm
I chose Binary Search because it is fast and efficient. It reduces the search space by half each step, making it much faster than checking every element one by one.

## Inputs, Outputs, Constraints

Inputs:
- A sorted list of numbers (generated automatically)
- A target number entered by the user

Outputs:
- Step-by-step explanation of the search
- Whether the number is found or not

Constraints:
- Binary Search only works on sorted lists
- The user must enter a valid number
- The user must generate a list before searching

## Computational Thinking

Decomposition:
- Generate a sorted list
- Accept user input
- Perform binary search
- Display steps and result

Pattern Recognition:
- Repeatedly check the middle value
- Decide to go left or right

Abstraction:
- The user does not see internal code
- Only sees inputs and results

Algorithm Design:
1. Start with the full list
2. Find the middle value
3. Compare with the target
4. Eliminate half of the list
5. Repeat until found or finished

## How to run

Install dependencies:
pip install gradio

Run the app:
python app.py

## Demo Screenshots

### Generate List
![Generate List](screenshots/generate.png)

### Found Example
![Found Example](screenshots/found.png)

### Not Found Example
![Not Found Example](screenshots/notfound.png)

### Invalid Input Example
![Invalid Input Example](screenshots/invalid.png)

## Testing & Verification

I tested the app with:
- Numbers that exist in the list
- Numbers that do not exist
- Invalid inputs such as text

The app correctly:
- Generates sorted lists
- Finds numbers using binary search
- Shows step-by-step results
- Handles invalid input properly

## Author
Ami Satsangi