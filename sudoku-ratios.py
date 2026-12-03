def ratio_pairs(r, n=9):
    """Enumerates pairs of Sudoku digits with a given ratio.
    
    Required Inputs:
        r (int) - Ratio to find digit pairs for.
    
    Optional Inputs:
        n (int) - Maximum digit to consider. Default 9.
    
    Outputs:
        (list) - List of 2-tuples of digit pairs with ratio r. Each pair is
            given in nonincreasing order.
    """
    
    # Initialize list
    pairs = []
    
    # Consider all nonincreasing pairs of digits from 1 through n
    for i in range(1, n+1):
        for j in range(1, i+1):
            if i/j == r:
                pairs.append((i, j))
    
    return pairs

#------------------------------------------------------------------------------

def enumerate_ratios(n=9):
    """Enumerates possible ratios of Sudoku digits and their possible pairs.
    
    Optional Inputs:
        n (int) - Maximum digit (and therefore maximum ratio) to consider.
            Default 9.
    
    Outputs:
        (dict) - Dictionary with possible ratios as keys and lists of
            corresponding digit pairs as values.
    """
    
    # Initialize dictionary
    ratios = dict()
    
    # Enumerate possibilities for every possible ratio
    for r in range(1, n+1):
        ratios[r] = ratio_pairs(r, n=n)
    
    return ratios

#------------------------------------------------------------------------------

def print_ratios(file=None, n=9):
    """Prints possible ratios of Sudoku digits and how to produce them.
    
    Optional Inputs:
        file (str) - Output file path. Default None, in which case the results
            are printed to the screen.
        n (int) - Maximum digit (and therefore maximum ratio) to consider.
            Default 9.
    
    Outputs:
        (None) - Returns nothing, but prints formatted results to the screen or
            to an indicated file.
    """
    
    # Initialize output string
    s = ""
    
    # Generate ratio dictionary
    ratios = enumerate_ratios(n=n)
    
    # Print contents of dictionary
    for r in range(1, n+1):
        if r > 1:
            s += "\n\n"
        s += (f"R = {r} ({len(ratios[r])} " +
              f"pair{'s' if len(ratios[r]) > 1 else ''}):\n\t")
        first = True
        for p in ratios[r]:
            if first == True:
                first = False
            else:
                s += ", "
            s += f"({p[0]},{p[1]})"
    s += "\n"
    
    # Print string to screen or file
    if file == None:
        print(s)
    else:
        with open(file, 'w') as f:
            f.write(s)

#------------------------------------------------------------------------------

print_ratios()
print_ratios("sudoku_ratios.txt")
input("Press any key to continue...")
