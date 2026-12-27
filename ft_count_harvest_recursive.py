def ft_count_harvest_recursive():
    harvest_input = int(input("Days until harvest: "))

    def helper (n):
       if n > harvest_input:
           print("Harvest time!")
           return
       print("Day ",n)
       helper(n + 1)

    helper(1)
