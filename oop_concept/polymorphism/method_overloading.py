class Calculator:#method overloading same method but differnt parametres  !!!! python doesnot support method overloading
    def add(self,n1,n2):#this will remove form python memory due to line by line excution, the curent one will be in python memory
        return n1+n2
    
    def add(self,n1,n2,n3):
        return n1+n2+n3
    
    def add(self,n1,n2,n3,n4):#this is the current one in python memnory
        return n1+n2+n3+n4
    
    
add_instcne=Calculator()
# add_instcne.add(2,3)
# add_instcne.add(2,3,5)
add_instcne.add(2,3,6,4)
