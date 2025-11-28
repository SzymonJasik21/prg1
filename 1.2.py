def f(amount_to_pay):
    coins = [5,2,1]
    count = 0
    remaining_amount = amount_to_pay 

    for payment in coins:
        num_coins = remaining_amount // payment
        count += num_coins
        remaining_amount -= num_coins * payment

        if remaining_amount == 0:
              break


    return count 
    f(23)
    f(8)