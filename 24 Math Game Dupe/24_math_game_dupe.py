import random
import ast
import time

def generate_easy_nums():
    while True:
        first_num = random.randint(1,2)
        second_num = random.randint(1, 9)
        third_num = random.randint(1, 9)
        fourth_num = random.randint(1, 9)
        numbers = [first_num, second_num, third_num, fourth_num]
        #print(numbers, is_solvable(24, numbers))
        if is_solvable(target, numbers) >= 11:
            return numbers
            break

def generate_medium_nums():
    while True:
        first_num = random.randint(1,9)
        second_num = random.randint(1, 9)
        third_num = random.randint(1, 9)
        fourth_num = random.randint(1, 9)
        numbers = [first_num, second_num, third_num, fourth_num]
        #print(numbers, is_solvable(24, numbers))
        if 4 <= is_solvable(target, numbers) < 11:
            return numbers
            break

def generate_hard_nums():
    while True:
        first_num = random.randint(1,13)
        second_num = random.randint(1, 13)
        third_num = random.randint(1, 13)
        fourth_num = random.randint(1, 13)
        numbers = [first_num, second_num, third_num, fourth_num]
        #print(numbers, is_solvable(24, numbers))
        if 0 < is_solvable(target, numbers) <= 3:
            return numbers
            break

def is_solvable(target, numbers):
    expressions = [str(n) for n in numbers]
    solutions = solve(target, numbers, expressions)
    return len(solutions)

def solve(target, numbers, expressions):
    total_solutions = set()
    if len(numbers) == 1:
        if abs(numbers[0] - target) < 1e-6:
            return {expressions[0]}
        else:
            return set()
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j:
                pair = (numbers[i], numbers[j])
                leftover = []
                leftover_expressions = []
                for k in range(len(numbers)):
                    if i != k and j != k:
                        leftover.append(numbers[k])
                        leftover_expressions.append(expressions[k])

                # addition       
                result = numbers[i] + numbers[j]
                new_list = leftover + [result]
                combined_expr = f"({expressions[i]}+{expressions[j]})"
                new_expressions = leftover_expressions + [combined_expr]
                total_solutions |= solve(target, new_list, new_expressions)

                # subtraction
                result = numbers[i] - numbers[j]
                new_list = leftover + [result]
                combined_expr = f"({expressions[i]}-{expressions[j]})"
                new_expressions = leftover_expressions + [combined_expr]
                total_solutions |= solve(target, new_list, new_expressions)

                # multiplication
                result = numbers[i] * numbers[j]
                new_list = leftover + [result]
                combined_expr = f"({expressions[i]}*{expressions[j]})"
                new_expressions = leftover_expressions + [combined_expr]
                total_solutions |= solve(target, new_list, new_expressions)

                # division
                if numbers[j] != 0:
                    result = numbers[i] / numbers[j]
                    new_list = leftover + [result]
                    combined_expr = f"({expressions[i]}/{expressions[j]})"
                    new_expressions = leftover_expressions + [combined_expr]
                    total_solutions |= solve(target, new_list, new_expressions)
    return total_solutions

def eval_node(node):
    if isinstance(node, ast.Constant):
        return node.value
    elif isinstance(node, ast.BinOp):
        left_value = eval_node(node.left)
        right_value = eval_node(node.right)
        if isinstance(node.op, ast.Add):
            return left_value + right_value
        if isinstance(node.op, ast.Sub):
            return left_value - right_value
        if isinstance(node.op, ast.Mult):
            return left_value * right_value
        if isinstance(node.op, ast.Div):
            if right_value != 0:
                return left_value/right_value
            else: 
                raise ValueError("Division by zero")
        else:
            raise ValueError("Did not input only integers or only +, -, *, /, and ()")
    else:
        raise ValueError("Invalid expression.")

def safe_evaluate(expr_string):
    try:
        parsed = ast.parse(expr_string, mode="eval").body
        return eval_node(parsed)
    except SyntaxError:
        raise ValueError("Not a valid expression.")

def output_number():
    while True:
        level = input("Choose: easy/medium/hard:\n").lower()

        if level == "easy":
            numbers = generate_easy_nums()
            break
        elif level == "medium":
            numbers = generate_medium_nums()
            break
        elif level == "hard":
            numbers = generate_hard_nums()
            break
        else:
            level = input("Typo or extra space. Choose again: easy/medium/hard:\n").lower()
    return numbers

def time_convert(sec):
    mins = int(sec//60)
    secs = int(sec % 60)
    print(f"That took {mins} minutes and {secs} seconds!\n")

print("\nWelcome to the 24-math game spin-off!")
print("Rules: Use each of the four numbers once with the operators  + - * /  to get the target number.")
target = int(input("What would you like your target number to be?\n"))
numbers = output_number()

while True:
    start_time = time.time()
    user_answer = input(f"Your numbers are: {numbers}. \nUse +, -, *, /, and parenthesis () to type your solution.\n")
    try:
        if abs(safe_evaluate(user_answer) - target) < 1e-6:
            print("Correct!")
            end_time = time.time()
            time_convert(end_time - start_time)
            again = input("try again? y/n\n")
            if again == "y":
                target = int(input("What would you like your target number to be?\n"))
                numbers = output_number()
            if again == "n":
                break
        else:
            print("incorrect, try again!\n")
    except ValueError as e:
        print(e)
    
