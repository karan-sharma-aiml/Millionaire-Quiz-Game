Questions = [
    ["What is the world’s fastest bird?", "Ostrich", "Peregrine Falcon", "Eagle", "Hummingbird", 2],
    ["What is a group of crows called?", "Murder", "Flock", "Swarm", "Herd", 1],
    ["How many hearts does an octopus have?", "One", "Two", "Three", "Four", 3],
    ["What is the group of pandas known as?", "Herd", "Pack", "Embarrassment", "Squad", 3],
    ["In what year did the Berlin Wall fall?", "1987", "1989", "1991", "1993", 2],
    ["What is the capital city of Brazil?", "São Paulo", "Rio de Janeiro", "Brasília", "Salvador", 3],
    ["Who wrote “Pride and Prejudice”?", "Charlotte Brontë", "Emily Brontë", "Jane Austen", "Mary Shelley", 3],
    ["What is the main ingredient in guacamole?", "Tomato", "Onion", "Avocado", "Cilantro", 3],
    ["Who painted the Mona Lisa?", "Vincent van Gogh", "Michelangelo", "Leonardo da Vinci", "Pablo Picasso", 3],
    ["What is the largest mammal in the world?", "African elephant", "Blue whale", "Giraffe", "Hippopotamus", 2]
]

prizes = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]

for Question in Questions:
    i = 0
    print(Question[0])
    print(f"a. {Question[1]}")
    print(f"b. {Question[2]}")
    print(f"c. {Question[3]}")
    print(f"d. {Question[4]}")

#check whether  the answer is correct or not
    a = int(input("Enter your answer. 1 for a, 2 for b. 3 for c. 4 for d\n"))
    if (Question[5] ==a):
        print("correct answer")
    else:
        print("Incorrect, the question is wrong")
        print("Better luck next time")
        break
    print(f"you won {prizes[i]}")
    i += 1
