HOUSING PRICE PREDICTOR

OVERWIEW

This project is a small, neat program that figures out a house's price based only on its size.
The main idea was to build the entire price-guessing math rule completely from scratch using pure Python. We did not use any large, complicated math libraries, we wrote the core formulas ourselves to prove we understand the process.

FEATURES

The program's capabilities are simple and focused: it automatically determines the best straight-line math rule (the pattern) from the existing house data. Using this rule, the program can then take a new size entered by the user and instantly guess the final price. All of this is made reliable and easy to check because the code is neatly organized and separated into five different files.

TECHNOLOGIES/TOOLS USED

The core technology behind this project is Pure Python, which means we didn't rely on huge, complicated external math libraries to do the main job; we wrote the formulas ourselves. The documentation for this project, was created using Markdown, which is a simple way to format text so it's clean and easy to read.

STEPS TO INSTALL AND RUN THE PROJECT

Requirement: Have Python 3 installed.
2. Get Files: Put all project files in one folder.
3. Run: Open your command line in that folder 
4. Input: When prompted, type the house size and press Enter.
5. Output: The final price guess appears instantly.

INSTRUCTIONS FOR TESTING

To ensure the program works, testing involves two quick checks: First, you must check the math by manually calculating the correct Slope (m) and Intercept (b) for a small set of data, and then confirming the Model Core code calculates the exact same numbers. Second, you check the program flow by picking a test house size, manually calculating what the final price should be, running the Main Program with that test size, and confirming the final price displayed exactly matches your manual calculation

