def arithmetic_arranger(problems, show_answers=False):
    # 1️ Validar cantidad
    if len(problems) > 5:
        return "Error: Too many problems."

    #2️ Preparar listas
    first_line = []
    second_line = []
    lines = []
    answers = []

    # 3 Procesar cada problema
    for problem in problems:
        parts = problem.split()
        if len(parts) != 3:
            return "Error: Each problem must contain two operands and one operator."

        num1, operator, num2 = parts

        # Validar operador
        if operator not in ('+', '-'):
            return "Error: Operator must be '+' or '-'."

        # Validar dígitos
        if not num1.isdigit() or not num2.isdigit():
            return "Error: Numbers must only contain digits."

        # Validar longitud
        if len(num1) > 4 or len(num2) > 4:
            return "Error: Numbers cannot be more than four digits."


        width = max(len(num1), len(num2)) + 2

        first_line.append(num1.rjust(width))
        second_line.append(operator + num2.rjust(width - 1))
        lines.append("-" * width)

        if show_answers:
            if operator == '+':
                result = str(int(num1) + int(num2))
            else:
                result = str(int(num1) - int(num2))
            answers.append(result.rjust(width))

    arranged = "    ".join(first_line) + "\n" + "    ".join(second_line) + "\n" + "    ".join(lines)
    if show_answers:
        arranged += "\n" + "    ".join(answers)

    return arranged

    return "All problems validated successfully."

print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"]))
