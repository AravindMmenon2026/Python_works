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
        movie = [m for m in self.films if m["id"]==id][0]
        movie.update(kwargs)
        print("movie has been updated...")

    def destroy_movie(self,id=None):
        movie= [m for m in self.films if m["id"]==id][0]
        self.films.remove(movie)
        print("movie has been deleted")
                      
movie_instance=Movie()
movie_instance.add_movie(id=1,title="kgf",genre="action",language="telengu",run_time=160)
movie_instance.add_movie(id=2,title="kgf2",genre="action",language="telengu",run_time=160)
movie_instance.add_movie(id=3,title="Drishyam2",genre="drama",language="malayalam",run_time=160)

#movie_instance.list_movie()
#movie_instance.movie_retrive(id=3)
#movie_instance.update_movie(id=3,genre="thriller",runtime=140)
#movie_instance.movie_retrive(id=3)
movie_instance.destroy_movie(id=2)
movie_instance.list_movie()


