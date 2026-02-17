class Stack:

    def __init__(self):
        self.__elements = []

    def push(self, element):
        self.__elements.append(element)

    def pop(self):
        if not self.is_empty():
            return self.__elements.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.__elements[-1]
        return None

    def is_empty(self):
        return len(self.__elements) == 0

    def size(self):
        return len(self.__elements)

    def view_all(self):
        return self.__elements[::-1]
