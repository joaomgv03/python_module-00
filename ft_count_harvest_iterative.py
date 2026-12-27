def ft_count_harvest_iterative():
    harvest_input = int (input("Days until harvest: "))
    i: int
    for i in range(1, harvest_input + 1):
        print("Day ", i)
    print("Harvest time!")
    
