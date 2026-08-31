import random
import string
print("Welcome to our Random Password generator")
def main():
    length=int(input("Enter the length of passwoord you want: "))
    lowerD=string.ascii_lowercase
    upperD=string.ascii_uppercase
    digitD=string.digits
    symbolsd=string.punctuation
    combineD=lowerD+upperD+digitD+symbolsd
    x=random.sample(combine,length)
    password="".join(x)
    print(password)   
    main()
main()    
