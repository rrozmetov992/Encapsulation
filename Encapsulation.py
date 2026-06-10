class BankHisobi:

    def __init__(self, ega, balans):
        self.ega = ega
        self.__balans = balans

    def balansni_korish(self):
        return f"Joriy balans: {self.__balans} so'm"

    def pul_kiritish(self, miqdor):
        if miqdor > 0:
            self.__balans += miqdor
        else:
            print("Xato!")


hisob = BankHisobi("Anvar", 500000)

hisob.pul_kiritish(150000)
print(hisob.balansni_korish())