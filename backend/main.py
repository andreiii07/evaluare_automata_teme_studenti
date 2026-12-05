from src import select_category, select_problem, testing, Compare_Res
 
def main():
    problema = None
    while problema is None:
        categorie = select_category()
        problema = select_problem(categorie)
    teste = testing(problema)
    file = Compare_Res()
    source = file.temporary()
    for pb_input, pb_output in teste:
        print(pb_input.name, file.compile_code(source, pb_input, pb_output))
 
if __name__ == "__main__":
    main()
 