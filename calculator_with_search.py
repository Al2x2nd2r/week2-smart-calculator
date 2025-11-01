# calculator_with_search.py
# Smart Calculator with Equation Solver
# Uses search concepts from Chapter 3
import operator
import re

class SmartCalculator:
    """
    A calculator that can solve simple equations using brute-force search.
    """

    def __init__(self):
        # Create a dictionary of basic math operations
        self.operations = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '^': operator.pow
        }

    def basic_calculate(self, num1, op, num2):
        """
        Perform a basic calculation using the given operator.
        Raises ValueError for unsupported operators and ZeroDivisionError for division by zero.
        """
        if op not in self.operations:
            raise ValueError(f"Unsupported operation: {op}")
        return self.operations[op](num1, num2)

    def solve_for_x(self, target, operation, known_value, x_position='left',
                    min_x=-100.0, max_x=100.0, step=0.1, tolerance=1e-6):
        """
        Solve simple equations like "x + 5 = 10" or "3 * x = 15" by searching for x.
        Returns the best approximate x (float) found in [min_x, max_x], or None if none found.
        """
        if step <= 0:
            raise ValueError("step must be > 0")
        current_x = min_x
        best_x = None
        best_difference = float('inf')

        while current_x <= max_x + 1e-12:
            try:
                if x_position == 'left':
                    result = self.basic_calculate(current_x, operation, known_value)
                else:
                    result = self.basic_calculate(known_value, operation, current_x)
            except ZeroDivisionError:
                current_x = round(current_x + step, 12)
                continue

            difference = abs(result - target)
            if difference <= tolerance:
                return round(current_x, 8)
            if difference < best_difference:
                best_difference = difference
                best_x = current_x

            current_x = round(current_x + step, 12)

        return best_x

    def equation_solver_menu(self):
        """
        Interactive menu to accept a single simple equation from the user and solve for x.
        Supported formats (examples):
          x + 5 = 10
          10 - x = 7
          3 * x = 15
          20 / x = 4
        """
        print("\n" + "="*50)
        print("EQUATION SOLVER (using search)")
        print("="*50)
        eq = input("Enter an equation (e.g. x + 5 = 10), or blank to exit: ").strip()
        if not eq:
            print("No equation entered.")
            return

        if '=' not in eq:
            print("Invalid format: missing '='")
            return

        left, right = map(str.strip, eq.split('=', 1))

        # Determine which side contains x and parse the other as target
        if 'x' in left and 'x' not in right:
            expr_side = left
            try:
                target = float(right)
            except ValueError:
                print("Right side must be a numeric target.")
                return
        elif 'x' in right and 'x' not in left:
            expr_side = right
            try:
                target = float(left)
            except ValueError:
                print("Left side must be a numeric target.")
                return
        else:
            print("Equation must contain exactly one 'x' on one side.")
            return

        # Try patterns: "x <op> number" OR "number <op> x"
        m_left = re.match(r'^\s*x\s*([\+\-\*/\^])\s*([-\d\.]+)\s*$', expr_side)
        m_right = re.match(r'^\s*([-\d\.]+)\s*([\+\-\*/\^])\s*x\s*$', expr_side)

        if m_left:
            op = m_left.group(1)
            known = float(m_left.group(2))
            x_pos = 'left'
        elif m_right:
            op = m_right.group(2)
            known = float(m_right.group(1))
            x_pos = 'right'
        else:
            print("Couldn't parse the expression. Use format like 'x + 5' or '10 - x'.")
            return

        try:
            result = self.solve_for_x(target, op, known, x_position=x_pos)
        except ValueError as e:
            print(f"Error: {e}")
            return

        if result is None:
            print("No solution found in the search range.")
        else:
            print(f"Approximate solution: x = {result}")

    def visualize_search(self, target, operation, known_value, x_position='left'):
        """
        Show a brief visualization/demo of the search process and then run the full search.
        Returns the found approximate x or None.
        """
        print("\nSEARCH VISUALIZATION")
        if x_position == 'left':
            print(f"Goal: find x where x {operation} {known_value} = {target}")
        else:
            print(f"Goal: find x where {known_value} {operation} x = {target}")

        sample_values = [-10, -5, 0, 5, 10, 15, 20]
        for x in sample_values:
            try:
                if x_position == 'left':
                    result = self.basic_calculate(x, operation, known_value)
                else:
                    result = self.basic_calculate(known_value, operation, x)
            except ZeroDivisionError:
                print(f"x = {x:6.2f} -> division by zero (skipped)")
                continue
            distance = abs(result - target)
            print(f"x = {x:6.2f} -> result = {result:8.4f} (off by {distance:.4f})")

        print("\nRunning full search (this may take a moment)...")
        return self.solve_for_x(target, operation, known_value, x_position=x_position)

def main():
    calc = SmartCalculator()
    while True:
        print("\n" + "="*50)
        print("SMART CALCULATOR WITH SEARCH")
        print("="*50)
        print("1. Basic Calculation")
        print("2. Solve Equation (using search)")
        print("3. See Search Visualization (demo)")
        print("4. About Search Algorithms")
        print("5. Exit")
        choice = input("Choose option (1-5): ").strip()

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

if __name__ == "__main__":
    main()




