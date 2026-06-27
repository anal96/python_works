class Grandparent:# multilevel inhertance
    def properties(self):
        print("grandparent properties")

class Parent(Grandparent):
    def house(self):
        print("Parent has house")

class Child(Parent):
    def soical_media_acc(self):
        print("child has soical media acc")

child_instance=Child()
child_instance.soical_media_acc()
child_instance.house()
child_instance.properties()