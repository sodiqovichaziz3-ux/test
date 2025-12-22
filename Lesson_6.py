
livers = ['alex', 'martin', 'juliet']
hotel = [
{
    "numbers": '1',
    "busy":False
},{
    "numbers": '2',
    "busy":False
},{
    "numbers": '3',
    "busy":False
    }
]


def create_user(arr):
    count = int(input("number: "))
    for i in arr:
        if i["busy"] :
            print("Room is busy")
        else:
            i["busy"] = True
            print("Комната заселилась")

while True:
    context = input("what do you want to do?: ")
    if context == "create":
        create_user(hotel)
    elif context == "add":
        create_user(hotel)


