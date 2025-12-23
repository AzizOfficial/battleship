
"""
    File: battleship.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program is a representation of the 
    game called "Battleship". The program draws a 10 by
    10 grid and takes input to place ships. 
"""

import sys

class GridPos:
    """This class represents a grid on the board

       The class defines the methods for constructing a grid 
       on the board. It keeps account of the grid's condition, whether
       it was hit or missed, and if there is a ship on the grid.
    """
    def __init__(self, x, y):
        """
            This function is the constructor of the class. 
            it takes the x and y value of the grid and places
            it on the board.
            
            Parameters:
                x: the x value of the grid
                y: the y value of the grid
            
            Returns:
                None
        """
        self._x = x 
        self._y = y
        self._id = "."
        self._ship = None
    
    def __str__(self):
        """
            This function is the string representation
            of the class. It determines if the grid has a
            ship or not. 
            
            Parameters:
                None
            
            Returns:
                a string of the grid's state
        """
        if self._ship == None:
            return "."
        else:
            return self._ship._type

class Board: 
    """This class represents a Battleship Board

       The class defines the methods for constructing a
       board for the game. It creates the grid and places
       ships in their designated positions. Also, 
       it determines the guess's condition if its legal or not.
    """
    def __init__(self):
        """
            This function is the constructor of the class. 
            it creates the borders for the class and places 
            the inner lists of the border to create a 10x10 board
            with grids
            
            Parameters:
                None
            
            Returns:
                None
        """
        # creates a 10 by 10 grid
        self._borders = []
        self._ships = []
        for i in range(10):
            inner_borders = []
            for j in range(10):
                inner_borders.append(GridPos(i, j))
            self._borders.append(inner_borders)

    def place_one_ship(self, info):
        """
            This function takes the input file's 
            information and assigns it to it's ship 
            type and position. It initializes a Ship
            object using the information and handles
            error cases.
            
            Parameters:
                info: a string of ship details
            
            Returns:
                None
        """
        # splits the info and assigns to appropriate variable
        parts = info.split()
        type_of_ship = parts[0]
        x1 = int(parts[1])
        y1 = int(parts[2])
        x2 = int(parts[3])
        y2 = int(parts[4])

        # Initializes ship object
        ship = Ship(type_of_ship, x1, y1, x2, y2)

        # checks if the type of ship is valid
        if len(ship._coordinates) != ship._size:
            print(f"ERROR: incorrect ship size: {info}")
            sys.exit(0)
        
        for coordinate in ship._coordinates:
            x = coordinate[0]
            y = coordinate[1]
            # checks if the x and y are within bounds
            if (x >= 0 and x < 10) and (y >= 0 and y < 10):
                # check if the location is empty
                if self._borders[x][y]._ship != None:
                    print(f"ERROR: overlapping ship: {info}")
                    sys.exit(0)
               
            else:
                # if it is out of bounds print error
                print(f"ERROR: ship out-of-bounds: {info}")
                sys.exit(0)

        for coordinate in ship._coordinates:
            x = coordinate[0]
            y = coordinate[1]
            self._borders[x][y]._ship = ship
        
        self._ships.append(ship)
       

    def user_guess(self, x, y):
        """
            This function takes a x and y value
            and determines if the guess has been 
            guessed before or not and if the ship 
            has been sunk. Also, it handles error 
            cases. 
            
            Parameters:
                x: a x coordinate
                y: a y coordinate
            
            Returns:
                None
        """
        # if the guess is within bounds
        if ((x >= 0 and x < 10) and (y >= 0 and y < 10)):
            grid_pos = self._borders[x][y]
        else:
            print("illegal guess")
            return

        if grid_pos._id == "X":
            print("hit (again)")
            return
        elif grid_pos._id == "miss":
            print("miss (again)")
            return

        if grid_pos._ship != None: 
            grid_pos._id = "X"
            # decreases ship health by 1
            grid_pos._ship._health -= 1
            # removes ship if health is 0
            if grid_pos._ship._health == 0:
                print("{} sunk".format(grid_pos._ship._type))
                self._ships.remove(grid_pos._ship)
                # end game if there are no more ships
                if len(self._ships) == 0:
                    print("all ships sunk: game over")
                    sys.exit(0)
            else:
                print("hit")
        else:
            grid_pos._id = "miss"
            print("miss")
    
    def fleet(self):
        """
            This function checks the occurences of 
            each ship and the validity of the ship
            input.
            
            Parameters:
                None
            
            Returns:
                None
        """
        # Valid ships
        fleet_count = {"A": 0, "B": 0, "P": 0, "D": 0, "S": 0}
        # check count for each ship
        for ship in self._ships:
            if ship._type in fleet_count:
                fleet_count[ship._type] += 1
            else:
                print(f"ERROR: fleet composition incorrect")
                sys.exit(0)
        # check if each ship has been accounted for more than once
        for v in fleet_count.values():
            if v != 1:
                print(f"ERROR: fleet composition incorrect")
                sys.exit(0)

    def __str__(self):
        output = ""
        for i in range(9, -1, -1):
            for j in range(10):
                output += str(self._borders[j][i]) + " "
            output += "\n"
        return output

class Ship:
    """This class represents a Ship

       The class defines the methods for constructing a ship
       based on it's abbreviation. It determines the health
       of the ship based on it's size and keeps count of the
       ship's health
    """
    def __init__(self, type_of_ship, x1, y1, x2, y2):
        """
            This function is the constructor of the class. 
            it takes the extracted info of the ship like 
            it's coordinates and type and assigns the 
            attributes of the ship
            
            Parameters:
                type_of_ship: the ships type abbreviation
                x1: an x coordinate of one end of the ship
                y1: a y coordinate of one end of the ship
                x2: an x coordinate of one end of the ship
                y2: a y coordinate of one end of the ship
            Returns:
                None
        """
        
        self._type = type_of_ship
       
        # health of ship is determined by letter
        if self._type == "A":
            type_of = "A"
            size = 5
        elif self._type == "B":
            type_of = "B"
            size = 4
        elif self._type == "D":
            type_of = "D"
            size = 3
        elif self._type == "S":
            type_of = "S"
            size = 3
        elif self._type == "P":
            type_of = "P"
            size = 2
        else:
            print(f"ERROR: fleet composition incorrect")
            sys.exit(0)
        self._size = size
        # calculates ship's coordinates
        self._coordinates = self.calculate(type_of,x1,y1,x2, y2)
        self._health = size

    def calculate(self, type, x1, y1, x2, y2):
        """
            This function calculates the coordinates
            of the ship and determines whether it 
            causes an error 
            
            Parameters:
                type: the type of ship 
                x1: an x coordinate of one end of the ship
                y1: a y coordinate of one end of the ship
                x2: an x coordinate of one end of the ship
                y2: a y coordinate of one end of the ship
            
            Returns:
                coordinates: the coordinates of the ship to place
                on the board
        """
        coordinates = []
        # if the ship is vertical
        if x1 == x2:
            if y1 < y2:
                start = y1
                end = y2 + 1 
            else:
                start = y2 
                end = y1 + 1
            # append vertical coordinates
            for y in range(start, end):
                coordinates.append([x1, y])
        # if the ship is horizontal
        elif y1 == y2:
            if x1 < x2:
                start = x1
                end = x2 + 1
            else:
                start = x2
                end = x1 + 1 
                # append horizontal coordinates
            for x in range(start, end):
                coordinates.append([x, y1])
        else:
            print(f"ERROR: ship not horizontal or vertical: " + \
            f"{type} {x1} {y1} {x2} {y2}")
            sys.exit(0)
        return coordinates 

    def __str__(self):
        return f"Type: {self._type} Health: {self._health}"

def main():
    board = Board()
    # takes the placement file and places the locations
    placement_file = input()
    f = open(placement_file, 'r')
    placement = f.readlines()
    f.close()
    for line in placement:
        board.place_one_ship(line.strip())
    # checks validity of ships
    board.fleet()
    # takes the guess file and places the guesses
    guesses_file = input()
    f = open(guesses_file, "r")
    lines = f.readlines()
    f.close()
    for line in lines:
        guess = line.strip().split()
        x = int(guess[0])
        y = int(guess[1])
        board.user_guess(x, y)
    else:
        print("illegal guess")

main()