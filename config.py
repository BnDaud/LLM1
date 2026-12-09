import os


def setProjectRoot():
    key = "PROJECTROOT"

    dirname = os.path.dirname(__file__)
  
    with open(".env" , "a+") as m:
        m.seek(0)
        f = m.read()
        if f"{key}={dirname}" not in f:
            m.write(f"{key}={dirname}\n")

        
            

    path = os.getcwd()

    print(path)




if __name__ == "__main__":
    setProjectRoot()