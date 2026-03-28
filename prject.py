class India():
    def Capital(self):
        print("New Dheli is the capital of India ")
    def language(self):
        print("Hindi is the most widely spoken language of India.")
    def type(self):
        print("India is a developing country.")
class USA():
    def Capital(self):
        print("Washington DC is the capital of USA ")
    def language(self):
        print("English is the most widely spoken language of USA")
    def type(self):
        print("USA is a hight tech country")
obj_ind = India()
obj_usa = USA()
for country in (obj_ind, obj_usa):
    country.Capital()
    country.language()
    country.type()