class Kareler():
    def __init__(self,max = 0):

        self.max = max
        self.kuvvet = 0

    def __iter__(self):

        return self
    def __next__(self):
        if (self.kuvvet <= self.max):
            sonuc = 2 ** self.kuvvet

            self.kuvvet += 1

            return sonuc
        else:
            self.kuvvet = 0
            raise StopIteration


kuvvet = Kareler(3)

for i in kuvvet:
    print(i)

iteration = iter(kuvvet)




