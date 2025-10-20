distance=int(input("Enter the Travelled Distance :"))
unit=input("Input type i.e K for kms or M for miles :")

if unit.upper() == "K" :
    converted=distance/1.609
    print(f"you have coverd {converted} miles")

elif unit.upper() == "M" :
    converted=distance*1.609
    print(f"you have converted {converted} kilometers")

else:
    print("wrong input")

