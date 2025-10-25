from random import *
def add(str):
        return str + '\n'
def checkfile(filename):
        try:
            with open(filename, 'r') as f:
                return True
        except:
            return False
def saveas(filename, type, filetext):
        num = 0
        fin = False
        while True:
            fin = True
            try:
                if num > 0:
                    with open(f'{filename}{num}.{type}', 'x') as f:
                        f.write(filetext)
                else:
                    with open(f'{filename}.{type}', 'x') as f:
                        f.write(filetext)
            except:
                num += 1
                fin = False
            if fin:
                break
def run(code, get_exception = bool()):
    try:
        exec(code)
        return(True)
    except Exception as e:
        if get_exception:
            return(e)
        else:
            return(False)
def solve(calculation):
    try:
        a = eval(calculation)
        return([eval(calculation), True])
    except Exception as e:
        return([e, False])



                     
                 
