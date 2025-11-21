from datetime import date

# == INSTRUCTIONS ==
#
# In these exercises you will build small classes.
#
# Some will have no methods. Some will have one or two simple methods. Some will
# have more complex methods.
#
# Here is an example of some exercise instructions and a solution.
#
# Class name: Greeter
# Purpose: say hello and goodbye to a user with a given name
# Methods:
#   1. Name: __init__
#      Arguments: one, a string representing a name
#   2. Name: say_hello
#      Arguments: none
#      Returns: a string like 'Hello, NAME!'
#   3. Name: say_goodbye
#      Arguments: none
#      Returns: a string like 'Goodbye, NAME!'
# Example usage:
#   > greeter = Greeter('Bobby')
#   > greeter.say_hello()
#   'Hello, Bobby!'
#   > greeter.say_goodbye()
#   'Goodbye, Bobby!'
#
# Example solution follows.

class Greeter():
    def __init__(self, name):
        self.name = name

    def say_hello(self):
        return 'Hello, ' + self.name + "!"

    def say_goodbye(self):
        return 'Goodbye, ' + self.name + "!"


# == EXERCISES ==

class Animal():
  def __init__(self):
      pass



class Vehicle():
  def __init__(self):
     pass



class Cat():
  def __init__(self):
     pass
  def speak(self):
    return 'miaow'



class Dog():
  def __init__(self):
     pass
  def speak(self):
    return 'woof'



class StringFormatter():
  def __init__(self):
     pass
  def block_caps(self, string):
    return string.upper()
  def lower_case(self, string):
    return string.lower()


class Calculator():
  def __init__(self):
     pass
  def add(self, num1, num2):
    return num1 + num2
  def multiply(self, num1, num2):
    return num1 * num2
  def subtract(self, num1, num2):
    return num1 - num2
  def divide(self, num1, num2):
    return num1 / num2



class Apprentice():
  def __init__(self, name, cohort):
     self.name = name
     self.cohort = cohort
  def format_details(self):
    return f'{self.name}, {self.cohort}'



class Cohort():
  def __init__(self, name, start, end):
     start = start.split('-')
     end = end.split('-')
     self.name = name
     self.start_date = date(int(start[0]), int(start[1]), int(start[2]))
     self.end_date = date(int(end[0]), int(end[1]), int(end[2]))
  def calculate_duration(self):
    return abs((self.start_date - self.end_date).days)




