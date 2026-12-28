class Person:
    # Attribute
    name = None
    id = None
    age = None
    height = None
    gender = None
    phone_no = None
    address = None
    email = None

    # Behaviour
    def talk(self):
        print("Hello")

    def eat(self):
        print("Hello")

    def doCodingQueston(self):
        print("Hello")


amit_obj_ref = Person()
amit_obj_ref.talk()
#amit_obj_ref.email = "amit@example.com"
print(amit_obj_ref.email)

# Person() creates an object. amit_obj_ref refers to it.