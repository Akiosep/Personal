import random

class Test:
    def __init__(self):
        # NOTE: This is parsed as 1 << 63 (not (1<<64) - 1)
        self.rng = random.randint(0, 1<<64 - 1)
        print("Initial rng:", self.rng)
        self.shuffle()
        print("After shuffle:", self.rng)

    def shuffle(self):
        vs = [15, 13, 28]
        qq = (1 << 64) - 1
        for i in range(len(vs)):
            if i % 2:
                self.rng ^= self.rng >> vs[i]
            else:
                self.rng ^= (self.rng << vs[i]) & qq

t = Test()