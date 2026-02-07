"""Spaceship game."""


class Crewmate:
    """Represent a Crewmate in the spaceship game."""

    def __init__(self, color: str, role: str, tasks: int = 10):
        """
        Initialize a Crewmate with the specified color, role, and tasks.

        Args:
            color (str): The color of the Crewmate.
            role (str): The role of the Crewmate.
            tasks (int, optional): The number of tasks the Crewmate has to complete (default is 10).
        """
        self.color = color.title()
        self.role = role.title()
        if self.role not in ["Crewmate", "Sheriff", "Guardian Angel", "Altruist"]:
            self.role = "Crewmate"
        self.tasks = tasks
        self.protected = False

    def __repr__(self):
        """Return a string representation of the Crewmate."""
        return f"{self.color}, role: {self.role}, tasks left: {self.tasks}."

    def complete_task(self):
        """Decrease the number of tasks the Crewmate has to complete by one."""
        if self.tasks > 0:
            self.tasks -= 1


class Impostor:
    """Represent an Impostor in the spaceship game."""

    def __init__(self, color: str):
        """Initialize an Impostor with the specified color."""
        self.color = color.title()
        self.kills = 0

    def __repr__(self):
        """Return a string representation of the Impostor."""
        return f"Impostor {self.color}, kills: {self.kills}."


class Spaceship:
    """Represent the spaceship in the game with Crewmates and Impostors."""

    def __init__(self):
        """Initialize the spaceship with empty lists for Crewmates, Impostors, and dead players."""
        self.crewmate_list = []
        self.impostor_list = []
        self.dead_players = []
        self.protected_crewmate = []

    def get_crewmate_list(self):
        """Return the list of Crewmates on the spaceship."""
        return self.crewmate_list

    def get_impostor_list(self):
        """Return the list of Impostors on the spaceship."""
        return self.impostor_list

    def get_dead_players(self):
        """Return the list of dead players."""
        return self.dead_players

    def add_crewmate(self, crewmate: Crewmate):
        """
        Add a Crewmate to the spaceship's crewmate list.

        If the Crewmate's color already exists in the crewmate_list, impostor_list, or dead_players,
        it won't be added, and a message will be printed.

        Args:
            crewmate (Crewmate): The Crewmate to be added to the spaceship.
        """
        if isinstance(crewmate, Crewmate):
            color_list = self.get_color()
            if not color_list:
                self.crewmate_list.append(crewmate)
                return
            else:
                for color in color_list:
                    if color == crewmate.color:
                        print(f"{crewmate.color} player already exists in Spaceship.")
                        return

                self.crewmate_list.append(crewmate)
                return

    def add_impostor(self, impostor: Impostor):
        """
        Add an Impostor to the spaceship's impostor list.

        If the Impostor's color is already in the crewmate_list with a valid role or there are already
        three impostors, it won't be added, and a message will be printed.

        Args:
            impostor (Impostor): The Impostor to be added to the spaceship.
        """
        role = self.get_role_of_player(impostor.color)
        color_list = self.get_color()
        if role in ["Crewmate", "Sheriff", "Guardian Angel", "Altruist"]:
            print(f"{impostor.color} can't be Impostor.")
            return
        elif len(self.impostor_list) == 3:
            print("No more than three impostors can be on Spaceship.")
            return
        else:
            if isinstance(impostor, Impostor):
                if not color_list:
                    self.impostor_list.append(impostor)
                    return
                else:
                    for color in color_list:
                        if color == impostor.color:
                            print(f"{impostor.color} player already exists in Spaceship.")
                            return
                        else:
                            self.impostor_list.append(impostor)
                            return

    def kill_impostor(self, sheriff: Crewmate, color: str):
        """
        Resolve the killing of an Impostor by a Sheriff or a Crewmate.

        If the Sheriff correctly identifies the Impostor, the Impostor is removed from the impostor_list,
        and added to the dead_players list. If the Crewmate incorrectly identifies the Impostor, the
        Crewmate is removed from the crewmate_list and added to the dead_players list.

        Args:
            sheriff (Crewmate): The Crewmate acting as the Sheriff.
            color (str): The color of the suspected Impostor.
        """
        color = color.title()
        if isinstance(sheriff, Crewmate):
            for player in self.crewmate_list:
                if sheriff == player and player.role == "Sheriff":
                    for impostor in self.impostor_list:
                        if color == impostor.color:
                            self.dead_players.append(impostor)
                            self.impostor_list.remove(impostor)
                            return

                    self.dead_players.append(sheriff)
                    self.crewmate_list.remove(sheriff)
                    return

    def revive_crewmate(self, altruist: Crewmate, dead_crewmate: Crewmate):
        """
        Revive a dead Crewmate using the Altruist's ability.

        If the Altruist correctly uses their ability, the dead Crewmate is revived, and the Altruist
        is added to the dead_players list.

        Args:
            altruist (Crewmate): The Crewmate with the role of Altruist.
            dead_crewmate (Crewmate): The Crewmate to be revived.
        """
        dead_role = self.get_role_of_player(dead_crewmate.color)
        if altruist.role == "Altruist" and dead_role != "Impostor":
            for cm in self.crewmate_list:
                if cm == altruist:
                    for dead in self.dead_players:
                        if dead == dead_crewmate:
                            self.crewmate_list.append(dead_crewmate)
                            self.dead_players.append(altruist)
                            self.crewmate_list.remove(altruist)
                            self.dead_players.remove(dead_crewmate)

    def protect_crewmate(self, guardian_angel: Crewmate, crewmate_to_protect: Crewmate):
        """
        Allow a Guardian Angel to protect a Crewmate after their own death.

        If the Guardian Angel successfully protects a Crewmate, the Crewmate's protected status is
        set to True, and the Guardian Angel's role is changed to "Crewmate".

        Args:
            guardian_angel (Crewmate): The Crewmate with the role of Guardian Angel.
            crewmate_to_protect (Crewmate): The Crewmate to be protected.
        """
        to_be_protected = self.get_role_of_player(crewmate_to_protect.color)
        if guardian_angel.role != "Guardian Angel":
            print(f"{guardian_angel.color} is not a guardian.")
            return
        elif to_be_protected == "Impostor":
            print("You can not protect Impostor")
            return
        else:
            if isinstance(guardian_angel, Crewmate) and guardian_angel in [dead for dead in self.dead_players]:
                if isinstance(crewmate_to_protect, Crewmate) and crewmate_to_protect not in [dead for dead in self.dead_players]:
                    if len(self.protected_crewmate) == 0:
                        crewmate_to_protect.protected = True
                        self.protected_crewmate.append(crewmate_to_protect.color)
                        return
                    else:
                        print("There is already a protected crewmate.")
                        return

    def kill_crewmate(self, impostor: Impostor, color: str):
        """
        Resolve the killing of a Crewmate by an Impostor.

        If the targeted Crewmate is not protected, they are removed from the crewmate_list and added
        to the dead_players list. If the targeted Crewmate is protected, the protection is removed.

        Args:
            impostor (Impostor): The Impostor attempting to kill a Crewmate.
            color (str): The color of the targeted Crewmate.
        """
        color = color.title()
        role = self.get_role_of_player(color)
        if role is None:
            print(f"There is no {color} player")
            return
        elif impostor not in [imp for imp in self.impostor_list]:
            print(f"There is no {impostor.color} impostor")
            return

        elif role != "Impostor":
            if color in self.protected_crewmate:
                self.protected_crewmate.remove(color)
                for crewmate in self.crewmate_list:
                    if crewmate.color == color:
                        crewmate.protected = False
                        return
            else:
                for crewmate in self.crewmate_list:
                    if crewmate.color == color:
                        self.crewmate_list.remove(crewmate)
                        self.dead_players.append(crewmate)
                        impostor.kills += 1
                        return
                    elif color not in [cm.color for cm in self.crewmate_list]:
                        print(f"There is no {color} player on the spaceship.")
                        return
        else:
            print("You can't kill another Impostor, silly!")

    def sort_crewmates_by_tasks(self):
        """Sort the Crewmates by the number of tasks left in ascending order."""
        return sorted(self.crewmate_list, key=lambda cm: cm.tasks, reverse=False)

    def sort_impostors_by_kills(self):
        """Sort the Impostors by the kills."""
        return sorted(self.impostor_list, key=lambda imp: imp.kills, reverse=True)

    def get_regular_crewmates(self):
        """Return a list of players who have a Crewmate role given."""
        crewmates = []
        for crew in self.crewmate_list:
            if crew.role == "Crewmate":
                crewmates.append(crew)
        return crewmates

    def get_role_of_player(self, color: str):
        """Return the role of a player based on their color."""
        color = color.title()
        for crewmate in self.crewmate_list:
            if crewmate.color == color:
                return crewmate.role
        for dead in self.dead_players:
            if dead.color == color:
                return dead.role
        for impostor in self.impostor_list:
            if impostor.color == color:
                return "Impostor"
        return None

    def get_color(self):
        """Get all colors."""
        color_list = []
        for crewmate in self.crewmate_list:
            color_list.append(crewmate.color)
        for impostor in self.impostor_list:
            color_list.append(impostor.color)
        for dead in self.dead_players:
            color_list.append(dead.color)

        return color_list

    def get_crewmate_with_most_tasks_done(self):
        """Return the Crewmate with most tasks done."""
        return min(self.crewmate_list, key=lambda cm: cm.tasks)

    def get_impostor_with_most_kills(self):
        """Return the Impostor with most kills."""
        return max(self.impostor_list, key=lambda imp: imp.kills)


if __name__ == "__main__":
    print("Spaceship.")

    spaceship = Spaceship()
    print(spaceship.get_dead_players())  # -> []
    print()

    print("Let's add some crewmates.")
    red = Crewmate("Red", "Crewmate")
    white = Crewmate("White", "Impostor")
    yellow = Crewmate("Yellow", "guardian angel", tasks=5)
    green = Crewmate("green", "Altruist")
    blue = Crewmate("BLUE", "Sheriff", tasks=0)

    print(red)  # -> Red, role: Crewmate, tasks left: 10.
    print(white)  # -> White, role: Crewmate, tasks left: 10.
    print(yellow)  # -> Yellow, role: Guardian Angel, tasks left: 5.
    print(blue)  # -> Blue, role: Sheriff, tasks left: 0.
    print()

    print("Let's make Yellow complete a task.")
    yellow.complete_task()
    print(yellow)  # ->  Yellow, role: Guardian Angel, tasks left: 4.
    print()

    print("Adding crewmates to Spaceship:")
    spaceship.add_crewmate(red)
    spaceship.add_crewmate(white)
    spaceship.add_crewmate(yellow)
    spaceship.add_crewmate(green)
    print(spaceship.get_crewmate_list())  # -> [Red, role: Crewmate, tasks left: 10., White, role: Crewmate, tasks left: 10., Yellow, role: Guardian Angel, tasks left: 4., Green, role: Altruist, tasks left: 10.]

    spaceship.add_impostor(blue)  # Blue cannot be an Impostor.
    print(spaceship.get_impostor_list())  # -> []
    spaceship.add_crewmate(blue)
    print()

    print("Now let's add impostors.")
    orange = Impostor("orANge")
    black = Impostor("black")
    purple = Impostor("Purple")
    spaceship.add_impostor(orange)
    spaceship.add_impostor(black)

    spaceship.add_impostor(Impostor("Blue"))  # Blue player already exists in Spaceship.
    spaceship.add_impostor(purple)
    spaceship.add_impostor(Impostor("Pink"))  # No more than three impostors can be on Spaceship.
    print(spaceship.get_impostor_list())  # -> Orange, Black and Purple
    print()

    print("The game has begun! Orange goes for the kill.")
    print(spaceship.get_regular_crewmates())
    spaceship.kill_crewmate(orange, "yellow")
    print(orange)  # -> Impostor Orange, kills: 1.
    spaceship.kill_crewmate(black, "purple")  # You can't kill another Impostor, silly!
    print(spaceship.get_dead_players())  # -> Yellow
    print()

    print("Yellow is a Guardian angel, and can protect their allies when dead.")
    spaceship.protect_crewmate(yellow, green)
    print(green.protected)  # -> True
    spaceship.kill_crewmate(orange, "green")
    print(green in spaceship.dead_players)  # -> False
    print(green.protected)  # -> False
    print()

    print("Green revives their ally.")
    spaceship.kill_crewmate(purple, "RED")
    spaceship.revive_crewmate(green, red)
    print(red in spaceship.dead_players)  # -> False
    print()

    print("Let's check if the sorting and filtering works correctly.")

    red.complete_task()
    print(spaceship.get_role_of_player("Blue"))  # -> Sheriff
    spaceship.kill_crewmate(purple, "blue")
    print(spaceship.sort_crewmates_by_tasks())  # -> Red, White
    print(spaceship.sort_impostors_by_kills())  # -> Purple, Orange, Black
    print(spaceship.get_regular_crewmates())  # -> White, Red

    # print(spaceship.kill_impostor(blue, "Orange"))  # orange die
    # print(spaceship.kill_impostor(blue, "Red"))  # blue die
    # print(spaceship.kill_impostor(white, "Black"))  # error
    # print(spaceship.kill_impostor(purple, "white"))  # error
    # print(spaceship.dead_players)
    # print(spaceship.impostor_list)
    # print(spaceship.crewmate_list)
    spaceship = Spaceship()
    impostor1 = Impostor("Black")
    impostor2 = Impostor("PURPLE")
    impostor3 = Impostor("Green")
    crewmate1 = Crewmate("Green", "Guardian Angel")

    spaceship.add_impostor(impostor1)
    spaceship.add_impostor(impostor2)
    spaceship.add_impostor(impostor3)
    spaceship.add_crewmate(crewmate1)
    print(spaceship.dead_players)
    print(spaceship.impostor_list)
    print(spaceship.crewmate_list)
