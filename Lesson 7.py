

names = [
    [1, 2, 3, 4],
    ['hello', 3, '5']
]



names.append('aziz')
names.insert(0, 'laziza')
names[1].insert(0, 'nigora')
print(names)

names[1].pop(4)
print(names)


names[2].remove('5')
print(names)

names[1][3] = 'salom'
print(names)

names_index = names[2].index('hello')
print(names_index)



names.clear()
print(names)


def normalize_bank_list_name(name):
    if name[-4:] != "bank":
        return name + "bank"
    return name
bank_list = ("Aloqabank", "Xalqbank", "SQB")
new_bank_list = []

for item in range(1, 2):
    if 'Aloqabank' in bank_list:
        print("Aloqabank in the list!")
    else:
        print("I don't know what is this?")
for bank in bank_list:
    if bank[-4:] != "bank":
        new_bank_list.append(bank + "bank")
    else:
        new_bank_list.append(bank)
print(new_bank_list)

while True:
    new = input("Enter the name of the new bank: ")
    if new in new_bank_list:
        print("It is already in the list!")
    else:
        new_bank_list.append(new)
        print(f'{new} added to the list!')
        print(new_bank_list)

