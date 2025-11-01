# week2-smart-calculator
# My GitHub Copilot Experience - Week 2

## What Worked Well
    The first thing that Copilot helped me with was my indentation. When I am inputting the example/template code into my workspace, the formatting is often incorrect. With one simple prompt in the Copilot chatbox, it can instantly correct my indentation and code structure. 

    Copilot also helps fill in any intentional gaps in the example code, for example this code didnt have any call to actually run the script. Copilot picked up on that and cleanly added a block of code to allow the script to actually run.

    Copilot was very effective at suggesting comments and inline documentation automatically.

## Challenges
    Sometimes Copilot would autocomplete too aggresively, I would press tab a few times to indent and it would automatically input full blocks of text. Additionaly, a notable ammount of thise code that was accidentally added didnt fit the logic I was aiming for.

    It occasionally misunderstoof what kind of data I wanted to work with, for example, strings vs numbers.

    With numbered functions, for example from line 173 to line 199, if you were to try and autofill the next number in the sequence, it would often autofill the previous number causing duplicate functions.

## Prompt Engineering Tips I Learned
    Be specific and clear with what you want Copilot to generate. Something like "Write a function that adds variable numbers together, and prints the results" will always work better than "Make a functioning calculator"

    Dont forget to use comments to guide Copilot, for example, above a block of code you can write "# Check for invalid input" to help generate validation logic. 

    If Copilot gives a bad response, you can reprompt it until its closer to what you are looking for. Additionaly, this issue may be caused by bad prompting. It helps to rephrase your comment or add a short explanation clarifying whay you need before reattempting the prompt.

## Code Copilot Generated

This first batch of code looks for short math problems that include an x like (x + 5) or (18 + x)
It spots where the x and the numbers are so the program can interpret what the user typed

    # Try patterns: "x <op> number" OR "number <op> x"
            m_left = re.match(r'^\s*x\s*([\+\-\*/\^])\s*([-\d\.]+)\s*$', expr_side)
            m_right = re.match(r'^\s*([-\d\.]+)\s*([\+\-\*/\^])\s*x\s*$', expr_side)

This second batch of code below is the main logic, or the menu, that runs the calculator
This code controls what the calculator does based on your menu choice, while also checking for mistakes like typos or dividing by zero.
If you enter 1, it does normal math, entering 2 opens a menu to solve equations, and so on up to the fifth menu


    if choice == '1':
            try:
                a = float(input("First number: ").strip())
                op = input("Operator (+ - * / ^): ").strip()
                b = float(input("Second number: ").strip())
                result = calc.basic_calculate(a, op, b)
                print(f"Result: {result}")
            except ValueError as e:
                print(f"Input error: {e}")
            except ZeroDivisionError:
                print("Error: division by zero.")
        elif choice == '2':
            calc.equation_solver_menu()
        elif choice == '3':
            print("Demo: solve x + 5 = 12")
            demo = calc.visualize_search(12, '+', 5, 'left')
            print(f"Demo result: x = {demo}")
        elif choice == '4':
            print("\nABOUT SEARCH ALGORITHMS")
            print("-" * 40)
            print("This program uses a simple linear (brute-force) search to find x.")
            print("It tries many x values in a range and returns the best approximation.")
        elif choice == '5':
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter 1-5.")

## My Productivity Assessment
-On a scale of 1-10, Copilot improved my coding speed by: *4 or 5*
Explanation: 

    Copilot allowed me to import the template code much faster than I normally can. Copying and pasting often messes up the formatting, and typing everything by hand can be time-consuming. With Copilot, I can paste the code, and then ask it to fix the structure and indentation for me. It also helps catch simple mistakes I might overlook, like spelling errors or any functions that were accidentally left open.