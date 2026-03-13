import art
print(art.logo)

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

secret_auction = {}


# print(secret_auction)

bidding_finished = False
while not bidding_finished:
    name = input("What is your name? ")
    bid_price = int(input("What is your bid? "))

    secret_auction[name] = bid_price

    should_continue = input("Are there any other bidders? Type 'yes' or 'no': ")

    if should_continue == "no":
        bidding_finished = True
        winner = max(secret_auction, key=secret_auction.get)
        highest_bid = secret_auction[winner]
        print(f"The winner is {winner} with a bid of ${highest_bid}")
    else:
        print("\n" * 100)
