from pathlib import Path
import subprocess
import tempfile
import sys
#import time

class Compare_Res:
    def temporary(self):
        print("Introdu rezolvarea si la final apasa ctrl+d:")
        with tempfile.NamedTemporaryFile(suffix = ".cpp", dir = Path(__file__).resolve().parents[2] / "temp", delete = False) as temp_file:
            temp_file.write(sys.stdin.read().encode())
        return temp_file.name
    def compile_code(self, source, pb_input, pb_output):
        executable = source + ".out"
        compilare = subprocess.run(['g++', source, '-o', executable], capture_output = True, text = True)
        if compilare.returncode == 0:
            
            #TODO: probabil aici (lin. 14) am de lucrat cu Firejail pentru a rula codul in siguranta 
            # sau am sa scriu asta in verify.py

            rezultat = subprocess.run([executable], input = Path(pb_input).read_text(), capture_output = True, text = True)
            
            #TODO: de verificat daca rezultatul se incadreaza in limitele de timp(si poate de memorie)
            
            if rezultat.stdout.strip() == Path(pb_output).read_text().strip():
                punctaj = True
                return punctaj
            punctaj = False
            
            #TODO: de returnat ceva in caz ca am un cod malitios(dupa implementarea Firejail)
        else:
            rezultat = compilare.stderr
            
            #TODO: cred ca ar trebui sa afisez eroarea din compilare
            
            punctaj = False
        return punctaj