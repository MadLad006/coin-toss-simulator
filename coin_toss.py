from random import randint

def main():

    try:
        tosses = int(input("How many tosses do you want to run? : ").replace(",", ""))

        if tosses <= 0:
            print("Please enter a positive integer.")
            return
    except ValueError:
        print("Invalid input. Please enter a positive integer.")
        return

    results = coin_toss(tosses)
    print_results(*results)


def coin_toss(tosses):

    heads_count = 0
    
    for _ in range(tosses):
        toss = randint(1, 2)
        if toss == 1:
            heads_count += 1
           
    tails_count = tosses - heads_count
    delta = abs(heads_count - tails_count)
    heads_perc = (heads_count / tosses) * 100
    tails_perc = (tails_count / tosses) * 100
    delta_perc = (delta / tosses) * 100

    return heads_count, tails_count, heads_perc, tails_perc, delta, delta_perc


def print_results(heads_count, tails_count, heads_perc, tails_perc, delta, delta_perc):
    
    print(f"Number of times heads was tossed: {heads_count:,}")
    print(f"Number of times tails was tossed: {tails_count:,}")
    print(f"Percentage of times heads was tossed: {heads_perc:.5f}%")
    print(f"Percentage of times tails was tossed: {tails_perc:.5f}%")
    print(f"Delta: {delta:,}")
    print(f"Delta percentage: {delta_perc:.7f}%")

if __name__ == "__main__":
    main()
