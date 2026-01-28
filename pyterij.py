import os, sys, subprocess, shutil

a = os.path.expanduser("~/z.c")
b = os.path.expanduser("~/z.so")
# your code inject here
print("""
⠀⠀⠀⠀⢀⡠⠤⠔⢲⢶⡖⠒⠤⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⣠⡚⠁⢀⠀⠀⢄⢻⣿⠀⠀⠀⡙⣷⢤⡀⠀⠀⠀⠀⠀⠀
⠀⡜⢱⣇⠀⣧⢣⡀⠀⡀⢻⡇⠀⡄⢰⣿⣷⡌⣢⡀⠀⠀⠀⠀
⠸⡇⡎⡿⣆⠹⣷⡹⣄⠙⣽⣿⢸⣧⣼⣿⣿⣿⣶⣼⣆⠀⠀⠀
⣷⡇⣷⡇⢹⢳⡽⣿⡽⣷⡜⣿⣾⢸⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀
⣿⡇⡿⣿⠀⠣⠹⣾⣿⣮⠿⣞⣿⢸⣿⣛⢿⣿⡟⠯⠉⠙⠛⠓
⣿⣇⣷⠙⡇⠀⠁⠀⠉⣽⣷⣾⢿⢸⣿⠀⢸⣿⢿⠀⠀⠀⠀⠀
⡟⢿⣿⣷⣾⣆⠀⠀⠘⠘⠿⠛⢸⣼⣿⢖⣼⣿⠘⡆⠀⠀⠀⠀ python injector (termux) by hngocuyen 
⠃⢸⣿⣿⡘⠋⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⡆⠇⠀⠀⠀⠀ use : python pyterij.py <file> <second to inject>
⠀⢸⡿⣿⣇⠀⠈⠀⠤⠀⠀⢀⣿⣿⣿⣿⣿⣿⣧⢸⠀⠀⠀⠀
⠀⠈⡇⣿⣿⣷⣤⣀⠀⣀⠔⠋⣿⣿⣿⣿⣿⡟⣿⡞⡄⠀⠀⠀
⠀⠀⢿⢸⣿⣿⣿⣿⣿⡇⠀⢠⣿⡏⢿⣿⣿⡇⢸⣇⠇⠀⠀⠀
⠀⠀⢸⡏⣿⣿⣿⠟⠋⣀⠠⣾⣿⠡⠀⢉⢟⠷⢼⣿⣿⠀⠀⠀
⠀⠀⠈⣷⡏⡱⠁⠀⠊⠀⠀⣿⣏⣀⡠⢣⠃⠀⠀⢹⣿⡄⠀⠀
⠀⠀⠘⢼⣿⠀⢠⣤⣀⠉⣹⡿⠀⠁⠀⡸⠀⠀⠀⠈⣿⡇⠀⠀
-----------------------------------------------------------------------
running a file...
-----------------------------------------------------------------------
""")

open('ngocuyencode.py','w').write(r"""
print("[----Pyterij]")
print("[suscess injector]")
print('Pyterij by hngocuyen')
print('github.com/hngocuyen')
print(globals())
"""
)

c = r"""
#include <Python.h>
#include <pthread.h>
#include <unistd.h>
#include <stdlib.h>
void* x(void* a) {
    char* p = getenv("DELAY");
    int d = p ? atoi(p) : 5;
    sleep(d);
    if (Py_IsInitialized()) {
        PyGILState_STATE g = PyGILState_Ensure();
        PyRun_SimpleString("import os; exec(open('ngocuyencode.py').read()) if os.path.exists('ngocuyencode.py') else print('file not found pls create ngocuyencode.py') ");
        PyGILState_Release(g);
    }
    return NULL;
}
__attribute__((constructor)) static void y() {pthread_t t;pthread_create(&t, NULL, x, NULL);pthread_detach(t);}
"""

def d():
    with open(a, "w") as f: f.write(c)
    try:
        h = subprocess.check_output(["python3-config", "--cflags"]).decode().strip()
        i = subprocess.check_output(["python3-config", "--ldflags", "--embed"]).decode().strip()
    except:
        h = subprocess.check_output(["python3-config", "--cflags"]).decode().strip()
        i = subprocess.check_output(["python3-config", "--ldflags"]).decode().strip()
    j = f"clang -shared -fPIC {a} -o {b} {h} {i} -lpthread"
    if os.system(j) != 0: sys.exit(1)

def e(f, s):
    if not os.path.exists(f): return
    m = os.environ.copy()
    m["LD_PRELOAD"] = b
    m["DELAY"] = s
    try: subprocess.run(["python", f], env=m)
    except KeyboardInterrupt: pass

if len(sys.argv) < 2: sys.exit(1)
l = sys.argv[1]
v = sys.argv[2] if len(sys.argv) > 2 else "5"
d()
e(l, v)
