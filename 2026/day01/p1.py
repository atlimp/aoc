
def main():
    with open("input") as f:
        data = f.read()
        lines = data.splitlines()

        numbers = [int(line) for line in lines]

        occurrences = {}
        for number in numbers:
            if number in occurrences:
                occurrences[number] += 1
            else:
                occurrences[number] = 1

        tuples = []
        for item, count in occurrences.items():
            tuples.append((item, count))

        tuples.sort(key=lambda x: x[1], reverse=True)

        product = 1
        for i in range(3):
            product *= tuples[i][0]

        print(product)        


if __name__ == "__main__":
    main()