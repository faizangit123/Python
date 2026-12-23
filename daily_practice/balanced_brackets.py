def balanced_brackets(text):
    """Check nested brackets, ignoring all other characters."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs and (not stack or stack.pop() != pairs[char]):
            return False
    return not stack


if __name__ == "__main__":
    assert balanced_brackets("f(x[0], {y})")
    assert balanced_brackets("")
    assert not balanced_brackets("([)]")
    assert not balanced_brackets("(")
    assert not balanced_brackets("]")
