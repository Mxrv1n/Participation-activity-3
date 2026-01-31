'''
Name: 3-8SeeingTheWorld
Author: Marvin Perez
Purpose: Participation activity. Perform a series of operations to a list.
Date: 01/30/2026

'''
placesToVisit = ["New York", "Rome", "Tokyo","Giza","Seoul","San Francisco","Las Vegas"]
#Print list in original order (Non alphabetical)
print(placesToVisit)
#Print list in alphabetical order without altering its original order
print(sorted(placesToVisit))
#Show that original order is unchanged
print(placesToVisit)
#Print list in reverse alphabetical order without changing original order
print(sorted(placesToVisit, reverse=True))
#Show that list is still in orignal order
print(placesToVisit)
#Reverse order of the list and print
placesToVisit.reverse()
print(placesToVisit)
#Reverse order again and print to show original order
placesToVisit.reverse()
print(placesToVisit)
#Sort list in aplhabetical order and print
placesToVisit.sort()
print(placesToVisit)
#sort list in reverse alphabetical order
placesToVisit.sort(reverse=True)
print(placesToVisit)