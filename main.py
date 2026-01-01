class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("Stack is empty")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("Stack is empty")

    def size(self):
        return len(self.items)


def is_balanced(brackets_string):
    stack = Stack()
    matching_brackets = {')': '(', ']': '[', '}': '{'}

    for bracket in brackets_string:
        if bracket in '([{':
            stack.push(bracket)
        elif bracket in ')]}':
            if stack.is_empty():
                return "Несбалансированно"
            if stack.peek() == matching_brackets[bracket]:
                stack.pop()
            else:
                return "Несбалансированно"

    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


# Пример использования:
if __name__ == "__main__":
    test_cases = [
        "(((([()]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{}",
        "{{[(])]}}",
        "[[{())}]"
    ]

    for test in test_cases:
        result = is_balanced(test)
        print(f"{test}: {result}")

    # Для интерактивного ввода:
    user_input = input("Введите строку со скобками: ")
    print(is_balanced(user_input))