def enumerate_ratios(r, n=9):
    """Enumerates pairs of Sudoku digits with a given ratio.
    
    Required Inputs:
        r (int) - Ratio to find digit pairs for.
    
    Optional Inputs:
        n (int) - Maximum digit to consider. Default 9.
    
    Outputs:
        (list(tuple(int))) - List of 2-tuples of digit pairs with ratio r. Each
            pair is given in nonincreasing order.
    """
    
    # Initialize list
    pairs = []
    
    # Consider all nonincreasing pairs of digits from 1 through n
    for i in range(1, n+1):
        for j in range(1, i+1):
            pass

#------------------------------------------------------------------------------

enumerate_ratios(2)
input()
