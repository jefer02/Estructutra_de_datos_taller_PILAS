from stack import Stack

class Backpack:

    def __init__(self):
        self.__stack = Stack()

    def pick_item(self, name):
        self.__stack.push(name)
        print(f"-> You stored: [{name}]")

    def use_last(self):
        item = self.__stack.pop()
        if item:
            print(f"<- You used: [{item}]")
        else:
            print("The backpack is empty! Nothing to use.")

    def see_top(self):
        item = self.__stack.peek()
        if item:
            print(f"👁 The item on top is: [{item}]")
        else:
            print("The backpack is empty, there is no top item.")

    def view_backpack(self):
        if self.__stack.is_empty():
            print("Current backpack: (Empty)")
        else:
            print(f"Current backpack (Top above): {self.__stack.view_all()}")
