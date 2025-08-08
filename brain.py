import random
import numpy as np

class Brain():
    data = []
    def __init__(self):
        self.generation = 20 # generation = 20 players
        self.result = []
        self.gen = []
        self.c = 0.0
        self.a = -1.0  # Larger weight range for more diversity
        self.b = 1.0
        for i in range(self.generation):
            self.gen.append([
                random.uniform(self.a, self.b), # w1
                random.uniform(self.a, self.b), # w2
                random.uniform(self.a, self.b), # w3
                random.uniform(self.a, self.b)  # w4 (bias)
            ])



    def what_move(self, i, pipe_data):
        weights = self.gen[i]
        if not weights in self.data:
            print(weights)
            with open("note1.txt", "a") as file:
                file.write(str(weights))
                file.write('\n')
                self.data.append(weights)

        w1 = weights[0]
        w2 = weights[1]
        w3 = weights[2]
        w4 = weights[3]  # Bias weight

        n1 = pipe_data[0] / 500.0  # Distance to top pipe
        n2 = pipe_data[1] / 500.0  # Distance to bottom pipe
        n3 = pipe_data[2] / 550.0  # Distance to pipe horizontally
        n4 = 1.0                   # Bias term

        fn = (w1*n1) + (w2*n2) + (w3*n3) + (w4*n4)

        # Proper sigmoid function: 1 / (1 + e^(-x))
        def sigmoid(fn):
            return 1 / (1 + np.exp(-fn))
            
        res = sigmoid(fn)

        if res > 0.5:
            return True  # Jump
        return False    # Don't jump


    def update_gen(self):
        self.data = []
        gen_with_result = []
        new_gen = []

        for i in range(self.generation):
            gen_with_result.append((self.gen[i], self.result[i]))

        gen_with_result.sort(key=lambda x: (-x[1]))

        sorted_gen = []
        for i in gen_with_result:
            sorted_gen.append(i[0])

        # Keep top 5 performers for more diversity
        new_gen.append(sorted_gen[0])  # Best
        new_gen.append(sorted_gen[1])  # Second best
        new_gen.append(sorted_gen[2])  # Third best
        new_gen.append(sorted_gen[3])  # Fourth best
        new_gen.append(sorted_gen[4])  # Fifth best

        # Weighted crossover function
        def weighted_crossover(x, n, y, m):
            total = n + m
            if total == 0:
                return [(x[j] + y[j]) / 2 for j in range(4)]
            return [((n / total) * x[j] + (m / total) * y[j]) for j in range(4)]

        # Children from first best 3
        top = gen_with_result
        new_gen.append(weighted_crossover(top[0][0], top[0][1], top[1][0], top[1][1]))
        new_gen.append(weighted_crossover(top[0][0], top[0][1], top[2][0], top[2][1]))
        new_gen.append(weighted_crossover(top[1][0], top[1][1], top[2][0], top[2][1]))
        new_gen.append(weighted_crossover(top[0][0], top[0][1], top[3][0], top[3][1]))
        new_gen.append(weighted_crossover(top[1][0], top[1][1], top[3][0], top[3][1]))

        # Add more random individuals for exploration
        for i in range(10):  # Add 10 random individuals
            new_gen.append([
                random.uniform(self.a, self.b),
                random.uniform(self.a, self.b),
                random.uniform(self.a, self.b),
                random.uniform(self.a, self.b)
            ])

        # Increase mutation rate for faster learning
        for i in new_gen:
            for j in range(4):
                if random.uniform(0.0, 1.0) <= 0.21:  # Increased from 0.1 to 0.15
                    i[j] += random.uniform(-0.15, 0.15)  # Increased mutation range

        # Keep top 4 performers for more diversity (noise wont exert on these)
        new_gen.append(sorted_gen[0])  # Best
        new_gen.append(sorted_gen[1])  # Second best
        new_gen.append(sorted_gen[2])  # Third best
        new_gen.append(sorted_gen[3])  # Fourth best

        print(f'Best:{sorted_gen[0]}')
        self.gen = new_gen
        self.result = []