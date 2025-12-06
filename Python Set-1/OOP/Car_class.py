class car:
    def __init__(self,brand, model,year):
        self.brand=brand
        self.model=model
        self.year=year

    def display_info(self):
        print(f"The brand of car is:{self.brand}, Model is:{self.model} & DOM is:{self.year}")

a=car("Tesla","Y", "2022")
b=car("Honda", "X", "2023")
      
        

a.display_info()
b.display_info()
    