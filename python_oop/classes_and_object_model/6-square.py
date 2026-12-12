#!/usr/bin/env python3
"""Module that defines a Square class with size, position and printing."""


class Square:
    """Represents a square."""

    def __init__(self, size=0, position=(0, 0)):
        """Initialize a new Square.

        Args:
            size (int): The size of the square's side. Defaults to 0.
            position (tuple): The (x, y) offset of the square.
                Defaults to (0, 0).
        """
        self.size = size
        self.position = position

    @property
    def size(self):
        """int: The size of the square's side."""
        return self.__size

    @size.setter
    def size(self, value):
        """Set the size of the square's side.

        Args:
            value (int): The new size.

        Raises:
            TypeError: If value is not an integer.
            ValueError: If value is less than 0.
        """
        if not isinstance(value, int):
            raise TypeError("size must be an integer")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    @property
    def position(self):
        """tuple: The (x, y) offset of the square."""
        return self.__position

    @position.setter
    def position(self, value):
        """Set the position of the square.

        Args:
            value (tuple): A tuple of 2 positive integers.

        Raises:
            TypeError: If value is not a tuple of 2 positive integers.
        """
        if (not isinstance(value, tuple) or len(value) != 2 or
                not all(isinstance(n, int) and n >= 0 for n in value)):
            raise TypeError("position must be a tuple of 2 positive integers")
        self.__position = value

    def area(self):
        """Return the area of the square."""
        return self.__size ** 2

    def my_print(self):
        """Print the square with the # character to stdout.

        If size is 0, print an empty line. The position is applied
        using newlines (y) and spaces (x).
        """
        print(self)

    def __str__(self):
        """Return the string representation of the square.

        Returns:
            str: The square drawn with #, offset by position,
            or an empty string if size is 0.
        """
        if self.__size == 0:
            return ""
        x, y = self.__position
        lines = [""] * y
        lines += [" " * x + "#" * self.__size for _ in range(self.__size)]
        return "\n".join(lines)
