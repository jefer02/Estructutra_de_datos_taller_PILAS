from backpack_stack import Backpack

if __name__ == "__main__":
    my_adventure = Backpack()

    print("--- START OF THE ADVENTURE ---")
    my_adventure.pick_item("Rusty Sword")
    my_adventure.pick_item("Health Potion")
    my_adventure.pick_item("Wooden Shield")

    my_adventure.view_backpack()
    my_adventure.see_top()

    print("\n--- YOU ENCOUNTER AN ENEMY ---")
    my_adventure.use_last()
    my_adventure.use_last()

    print("\n--- FINAL STATE ---")
    my_adventure.view_backpack()

    print("\n--- EMPTYING EVERYTHING ---")
    my_adventure.use_last()
    my_adventure.use_last()
