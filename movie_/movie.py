class Movie:
    def __init__(self):
        self.films=[]
    def add_movie(self,**kwargs):
        self.films.append(kwargs)
        print("movie has been added")
    def list_movie(self):
        print(self.films)
    def movie_retrive(self,id=None):
        data=[m for m in self.films if m["id"]==id][0]
        print(data)
    def update_movie(self,id=None,**kwargs):
        movie=[m for m in self.films if m["id"]==id][0]
        movie.update(kwargs)
        print("movie has been updated")
    def delete_movie(self,id=None):
        movie=[m for m in self.films if m["id"]==id][0]
        self.films.remove(movie)
        print("movie has been deleted...")




movie_instsance=Movie()
movie_instsance.add_movie(id=1,title="kgf",genre="action",language="telugu",runtime=160)
movie_instsance.add_movie(id=2,title="bahubali",genre="action",language="telugu",runtime=180)
movie_instsance.add_movie(id=3,title="rrr",genre="action",language="telugu",runtime=150)
#movie_instsance.list_movie()
movie_instsance.movie_retrive(id=2)
movie_instsance.movie_retrive(id=3)
movie_instsance.update_movie(id=2,title="puthiyamugham",runtime=140,language="malayalam")
movie_instsance.movie_retrive(id=2)
movie_instsance.delete_movie(id=2)
movie_instsance.list_movie()
