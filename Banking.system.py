class BankAccount:
  
  def __init__(self):
        self.name = ""
        self.Ac = ""
        self.balance = 0.0  
        self.transactions = []
  def input(self):
        
    self.name = input("Enter the Name :")
    if self.name.isdigit():
      raise ValueError("Numeric Words is not allowed in name...")
       
    while True:
            try:
                self.Ac = input("Enter the Account Number :")

                if not self.Ac.isdigit():
                    raise ValueError("Account Number must contain only numbers")

                if self.Ac in account:
                    raise ValueError("Account number already exists!")

                break

            except ValueError as v:
                print(v)
    while True :  
        try:
          self.balance = float(input("Enter the Current Balance :"))
          break
        except ValueError:
           print("Please Enter a Numeric Values...Try Again")       
           
  def Show(self): 
        print("_________________________DETAILS____________________________")   
        print(f"Name :{self.name}")
        print(f"Accont Number :{self.Ac}")
        print(f"Current Balance :{self.balance}")
        print("_______________________________________________")

  def WithDraw(self):
      while True: 
       try: 
         amount = float(input("Enter the Withdraw Amount :"))

         if amount <= 0:
                raise ValueError("Withdraw Amount must be positive")

         if amount > self.balance:
            raise ValueError("Insufficient Balance......")
                
         self.balance=self.balance - amount
         self.transactions.append(f"withdraw :-{amount}")
         print("===============================================")
         print(f"The Remening Balance :{self.balance}") 
         break
       except ValueError as v: 
          print(v)
           

  def Deposite(self):
    while True:  
      try:  
        amount = float(input("Enter the Deposite Amount :"))
        if amount<=0:
           raise ValueError("Deposite Amount is must be Positive")
        self.balance=self.balance + amount
        self.transactions.append(f"Deposit : +{amount}")
        print("===============================================")
        print(f"The Updated Balance :{self.balance}")  
        break
      except ValueError as v:
         print(v)   

  def transactionHostory(self):      
    if not self.transactions:
      print("No Transactions Found!")
    else:
        for transaction in self.transactions:
            print(transaction)

    print("==========================================") 

account = {}              
print("==========================BANKING SYSTEM MENU===========================")
ch = 'y'
while ch == 'y' or ch == 'Y':
  print("CREATE ACCOUNT PRESS 1")
  print("SHOW ACCOUNT PRESS 2")
  print("WITHDRAW PRESS 3")
  print("DEPOSITE PRESS 4")
  print("TRANSACTION HISTORY PRESS 5")
  print("EXIT PRESS 6")
  
  try:
    choise = int(input("Enter the Choise :"))
  except ValueError:
    print("Please enter a number between 1 and 5")
    continue
  match choise:
        case 1:
            b = BankAccount()

            if b.input() != False:
                if b.Ac in account:
                   print("Account number already exists!")
                   print("Please choose another account number.")
                else:
                   account [b.Ac] = b
                   print("Account Created Successfully!")

        case 2:
            ac = input("Enter Account Number :")

            if ac in account:
                account[ac].Show()
            else:
                print("Account Not Found!")      

        case 3:
            ac = input("Enter Account Number :")
            if ac in account:
                account[ac].WithDraw()
            else:
              print("Account Not Found!")   

        case 4:
            ac = input("Enter the Account Number :")
            if ac in account:
                account[ac].Deposite()
            else:
              print("Account Not Found!") 

        case 5:
           ac = input("Enter the Account Number :")      
           if ac in account:
              account[ac].TransactionHistory()
           else:
              print("Account Not Found!")  

        case 6:
            break  
            
        case _:
            print("Please Choose the Correct Number")  
  print("______________________________________________________________")  
  ch = input("If you want to continue press Y, for Stop press T : ")  

        
print("=================================================================") 
print("THANK YOU FOR USING THIS SYSTE!")