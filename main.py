from ListFunc import list_functions

if __name__=="__main__":
    library=input("Please input path to .so file >> ")
    print(list_functions(library))