SPACE_BETWEEN_PROBLEMS = '    '
SPACE_BETWEEN_OPERAND_AND_OPERATOR = ' '


def arithmetic_arranger(problems, show_answer=False):
    try:
        if len(problems) > 5:
            raise ValueError('Error: Too many problems.')
        data = [[], [], [], []]
        linecount = 3
        for problem in problems:
            if not ('+' in problem or '-' in problem):
                raise ValueError("Error: Operator must be '+' or '-'.")
            operator = '+' if '+' in problem else '-'
            operands = problem.split(operator)
            for operand in operands:
                if not operand.strip().isdigit():
                    raise ValueError('Error: Numbers must only contain digits.')
                if len(operand.strip()) > 4:
                    raise ValueError('Error: Numbers cannot be more than four digits.')
            operand_width = max(len(operands[0].strip()), len(operands[1].strip()))
            width = 1 + len(SPACE_BETWEEN_OPERAND_AND_OPERATOR) + operand_width
            data[0].append(operands[0].strip().rjust(width))
            data[1].append(operator + SPACE_BETWEEN_OPERAND_AND_OPERATOR + operands[1].strip().rjust(operand_width))
            data[2].append(''.rjust(width,'-'))
            if show_answer:
                if operator == '+':
                    answer = int(operands[0]) + int(operands[1])
                else:
                    answer = int(operands[0]) - int(operands[1])
                data[3].append(str(answer).rjust(width))
                linecount = 4
        output = '\n'.join([SPACE_BETWEEN_PROBLEMS.join(data[i]) for i in range(linecount)])

        return output
    except ValueError as e:
        return e.__str__()


def main():
    problems = ["44 + 815", "909 - 2", "45 + 43", "123 + 49", "888 + 40", "653 + 87"]
    output = arithmetic_arranger(problems)
    print(output)


main()
