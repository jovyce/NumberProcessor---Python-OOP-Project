'''Create a Python class called NumberProcessor that:
Accepts three variables in __init__:
1. a list of numbers
2. a title
3. a category
Has a method calculate_sum() that uses a for loop to find the sum of the numbers.
Has a method calculate_average() that returns the average of the numbers.
Create an object of the class and print:
1. the title
2. the category
3. the sum
4. the average'''



class NumberProcessor:
    def __init__(self, numbers, title, category):
        self.numbers = numbers
        self.title = title
        self.category = category

    def find_sum(self):
        total = 0
        for num in self.numbers:
            total += num
        return total

    def find_average(self):
        return self.find_sum() / len(self.numbers)
    
    def display_info(self):
        print("Title:", self.title)
        print("Category:", self.category)
        print("Sum:", self.find_sum())
        print("Average:", self.find_average())
        
title_input = input ("Enter input title: ")
category_input = input("Enter input category: ")
nums = [1012, 2340, 3670, 4310, 5680]
pn = NumberProcessor(nums, title_input, category_input)

pn.display_info()
