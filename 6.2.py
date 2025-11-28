def f(number,even ):
    num_str = str(number)
    beg_sum = 0

    for char_digit in num_str:
        digit = int(char_digit)
        check_even_digit = (digit % 2 == 0)
        if even == check_even_digit:
            beg_sum += beg_sum + digit 
        return beg_sum
    
    f(21312344, True)
