def recursive_count(base, count):
	if (count > base):
		return
	print("Day: ", count)
	return recursive_count(base, count + 1)

def ft_count_harvest_recursive():
	days_until_harvest = int(input("Days until harvest: "))
	recursive_count(days_until_harvest, 1)
	print("Harvest time!")

	
