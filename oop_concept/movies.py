class Movies:

    def __init__(self,title,genre,runtime,rating):#__init__ is the conturctor of the python used to intillize the object
        self.title=title
        self.genre=genre
        self.runtime=runtime
        self.rating=rating
    def dis_att(self):
        print(self.title,self.genre,self.runtime,self.rating)

movie1=Movies("RRR","Action",3,8.9)
movie2=Movies("Thudarum","Thriller",2.59,9.0)



movie1.dis_att()
movie2.dis_att()


