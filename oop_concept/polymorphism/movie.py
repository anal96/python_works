class Movie:
    def __init__(self):
        self.flim=[]

    def add_movies(self,**kwargs):
        self.flim.append(kwargs)
        print("Movie added")

    def list_movies(self):
        print(self.flim)

    def retrive_movie(self,id=None):
        data=[m for m in self.flim if m.get("id")==id]
        print(data)
    
    def update_movie(self,id=None,**kwargs):
        movie=[m for m in self.flim if m.get("id")==id][0]#for getting the 0th index
        movie.update(kwargs)
        print("the movie has been updated")

    def delete_movies(self,id=None):
        del_movie=[m for m in self.flim if m.get("id")==id][0]
        self.flim.remove(del_movie)
        print("the movies has been deleted")

movie_instance=Movie()
movie_instance.add_movies(id=1,title="kgf",genre="action",runtime=160,language="malayalam")
movie_instance.add_movies(id=2,title="kgf2",genre="action",runtime=160,language="malayalam")
movie_instance.add_movies(id=3,title="rrr",genre="action",runtime=160,language="malayalam")
movie_instance.add_movies(id=4,title="abcd",genre="action",runtime=160,language="malayalam")
# movie_instance.list_movies()
movie_instance.retrive_movie(id=2)
movie_instance.update_movie(id=3,genre="thriller",language="kannada")
movie_instance.delete_movies(id=2)
movie_instance.list_movies()