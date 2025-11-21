# == INSTRUCTIONS ==
#
# In these exercises you will define your own functions.
#
# Most functions will take a list or a dictionary as an argument, but some will
# take other arguments and some won't take any.
#
# The requirements will always start with the name of the function. Use this
# name exactly or the tests won't be able to find it.
#
# Then there will be a description of what the function should do. Note that
# some solutions will require more than one line of code.
#
# You won't find everything that you need in our materials. Use the Python Docs
# and Google liberally if you get stuck.

# == LIST EXERCISES ==

def first_element(list):
  return list[0]  



def second_element(list):
  return list[1]


def last_element(list):
  return list[-1]



def first_two_elements(list):
  return [list[0], list[1]]



def first_three_elements(list):
  return [list[0], list[1], list[2]]



def total(list):
  total = 0
  for num in list:
    total += num
  return total


def lowest_number(list):
  sorted_list = sorted(list)
  return sorted_list[0]
  


def highest_number(list):
  sorted_list = sorted(list)
  return sorted_list[-1]



def the_beatles():
  return ['john', 'paul', 'george', 'ringo']



def i_joined_the_beatles(string):
  beatles = ['john', 'paul', 'george', 'ringo']
  beatles.append(string)
  return beatles



def we_joined_the_beatles(list):
  beatles = ['john', 'paul', 'george', 'ringo']
  for name in list:
    beatles.append(name)
  return beatles



def remove_nones_from_list(list):
  no_none = []
  for item in list:
    if item != None:
      no_none.append(item)
  return no_none



def double_list(list):
  return list + list


def unique_elements(list):
    no_dupe = []
    for item in list:
      if no_dupe.count(item) == 0:
        no_dupe.append(item)
    return no_dupe


def add_to_list(list, item):
  list.append(item)
  return list



# == DICTIONARY EXERCISES ==

def new_band_member(dict):
  band = {"vocalist": "miss piggy", "lead_guitar": "scooter"}
  band.update(dict)
  return band



def all_values(dict):
  list = []
  for key in dict:
    list.append(dict[key])
  return list



def all_keys(dict):
  list = []
  for key in dict:
    list.append(key)
  return list



def remove_nones_from_dictionary(dict):
  to_pop = []
  for key in dict:
    if dict[key] == None:
      to_pop.append(key)
  for key in to_pop:
    dict.pop(key)
  return dict



def touch_in(place, time):
  dict = {}
  dict['entrypoint'] = place
  dict['time'] = time
  return dict

