class Bank:
    def __init__(self,name,branch,acc_no,ifsc_no,ammount):
        self.name=name
        self.branch=branch
        self.acc_no=acc_no
        self.ifsc_no=ifsc_no
        self.ammount=ammount

    def Name(self):
        print(f"1-Hii {self.name} welcome to Nayak Bank")
        
    def Branch(self):
        print(f"2-branch is {self.branch},Odisha")

    def account_num(self):
        print(f"3-Your Account number is {self.acc_no}")
    
    def ifsc_num(self):
        print(f"4-Your IFSC number is {self.ifsc_no}")
    
    def ammount_b(self):
        print(f"5-Your Availabe Balance is==>{self.ammount} Thank You!!!!!!")


user1=Bank("Prahallad Nayak","Khaira",125964789,"ISBA0012",30650)
user1.Name()
user1.Branch()
user1.account_num()
user1.ifsc_num()
user1.ammount_b()

print()

user2=Bank("Jeeban Biswal","Jirtal",85932142,"ISBA00189",120650)
user2.Name()
user2.Branch()
user2.account_num()
user2.ifsc_num()
user2.ammount_b()

print()

user3=Bank("Mihir Ku. Jena","Mangalpur",89315259,"UCOA0012",30650)
user3.Name()
user3.Branch()
user3.account_num()
user3.ifsc_num()
user3.ammount_b()

print()

user4=Bank("Subham Jena","Gopalpur",18932143289,"ISBUc415",890650)
user4.Name()
user4.Branch()
user4.account_num()
user4.ifsc_num()
user4.ammount_b()

print()

user5=Bank("Asis Panigrahi","bhadrak",12578921789,"UCA0012",78550)
user5.Name()
user5.Branch()
user5.account_num()
user5.ifsc_num()
user5.ammount_b()
