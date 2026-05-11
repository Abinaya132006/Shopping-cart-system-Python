print("="*40)
print("SHOPPING CART SYSTEM")
print("="*40)
print("THE PRODUCT IN THE CART ARE GIVEN BELOW")
print("1.Men t shirt\n 2.Men shirt\n 3.Women t shirt\n 4.Women shirt\n 5.Formal pants\n 6.Trouser\n 7.Jeans\n 8.Cargo pant\n 9.Mom fit for men\n 10.Night wear\n")
cart=[]
while True:
    print("="*40)
    print("1.ADD PRODUCT")
    print("2.REMOVE PRODUCT")
    print("3.REMOVE PRODUCT USING NAME")
    print("4.View cart")
    print("5.EXIT")
    print("="*40)
    choice=int(input("Enter your choice:"))
    if choice==1:
        name=input("Enter product name:")
        cart.append(name)
        print(cart)
    elif choice==2:
        if "Women t shirt" in cart:
            cart.remove("Women t shirt")
            print("Women t shirt removed from the cart")
        else:
            print("Women t shirt not found")
        print(cart)
    elif choice==3:
        name=input("Enter product name in cart:")
        if name in cart:
            cart.remove(name)
            print("The product removed from the cart")
            print(cart)
        else:
            print("Invalid")
    elif choice==4:
        print(cart)
    elif choice==5:
        print("Thank you!!\nVisit again")
        break
    else:
        print("Invalid choice")
   
