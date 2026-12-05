from pathlib import Path

#problem_path = Path({problema_dorita})

def testing(problem_path):
    teste = []
    for tests in (Path(problem_path)/"teste").iterdir():
        if tests.suffix == ".in":
            pb_input = tests
            pb_output = tests.with_suffix(".ok")
            teste.append((pb_input, pb_output))
    return teste
    
