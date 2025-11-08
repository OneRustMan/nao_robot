#soy nuevo
import sys
sys.path.append(".xzzxzxzxzzx/pynaoqi-python2.7-2.8.6.23-linux64-20191127_152327/lib/python2.7/site-packages")

from naoqi import ALProxy  # type: ignore  # noqa: F401

IP = "127.0.0.1"   # cámbialo por la IP del robot si aplica
PORT = 9559

mem = ALProxy("ALMemory", IP, PORT)
print("OK, proxy:", mem)
