class movies:
    def __init__(self,title,genre,runtime,rating):
        self.title=title
        self.genre=genre
        self.runtime=runtime
        self.rating=rating
    def display_attributes(self):
        print(self.title,self.genre,self.runtime,self.rating)

movie1=movies("don","crime thriller",2.0,5)

movie1.display_attributes()

    