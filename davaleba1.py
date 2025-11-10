class product:
    def __init__(self, name, unit_price, unit_sold = 0):
        self.name = name
        self.unit_price = unit_price
        self.unit_sold = unit_sold
    
    def revenue(self):
        return self.unit_price * self.unit_sold
    
    def __str__(self):
        return f"{self.name}: {self.unit_sold} units sold at ${self.unit_price}"
    
    

product1 = product("Wine", 25.50, 120)
product2 = product("Cheese", 15.75, 80)
product3 = product("Bread", 3.20, 300) 

print(product1)
print("Revenue:", product1.revenue())

print(product2)
print("Revenue:", product2.revenue())   

print(product3)
print("Revenue:", product3.revenue())


#davaleba 2 

class PerishableProduct(product):
    def __init__(self, name, unit_price, unit_sold = 0, expiry_date = "yyyy-mm-dd"):
    
        super().__init__(name, unit_price, unit_sold)
        self.expiry_date = expiry_date
        
    def __str__(self):
        return f"{self.name} (Perishable): {self.unit_sold} units sold at ${self.unit_price}, Expiry Date: {self.expiry_date}"
    
    def is_expired(self, tudey):
        return tudey > self.expiry_date 
    
    
milk = PerishableProduct("Milk", 2.50, 30, "2025-11-05")

print(milk)

print("2025-11-12 ვადა გასულია?", milk.is_expired("2025-11-31"))
print("2025-10-30 ვადა გასულია?", milk.is_expired("2025-10-30"))