def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	seed_type = seed_type.capitalize()
	message = f"{quantity} Unknown unit type"
	if (unit == "packets"):
		message = f"{quantity} packets available"
	elif(unit == "grams"):
		message = f"{quantity} grams total"
	elif(unit == "area"):
		message = f"covers {quantity} square meters"
	print(f"{seed_type} seeds: {message}")