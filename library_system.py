


books={"The Night Circus":"Erin Morgenstern", "The Road":"Cormac McCarthy", "Kafka On The Shore":"Haruki Murakami", "Name Of The Wind":"Patrick Rothfuss","Never Let Me Go":"Kazuo Ishiguro","Good Omens":"Tyrell Parrot","The Alchemist":"Paulo Coelho","Guide To The Galaxy":"Douglas Adams","Station Eleven":"Emily Micheal",}
print("Welcome to my digital Library!")
while True:
    print("1:Borrow Books")
    print("2:Return Books")
    print("3:View Books")
    print("4:Exit")
    choice=int(input("Choose from one of these options"))
    if choice==1:
        print(books)
        choice2=input("Which book would you like to borrow?")
        books.pop(choice2)
        print("Your book has been successfully borrowed")
    