
def ft_count_harvest_iterative():
	days_until_harvest = int(input("Days until harvest: "))
	counter = 1
	while(days_until_harvest >= counter):
		print(f"Day {counter}")
		counter += 1
	print("Harvest time!")


def ft_count_harvest_iterative_range():
	days_until_harvest = int(input("Days until harvest: "))
	for day in range(1, days_until_harvest + 1):
		print(f"Day {day}")
	print("Harvest time!")


# range(from, to (not included), step) 

