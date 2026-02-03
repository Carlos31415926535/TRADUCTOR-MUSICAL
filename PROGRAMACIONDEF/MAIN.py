import time
import sys
import os
import GUICARPETA.GUI as gui  
import threading
from PHYSICS.PHYSICSMAIN import loopphysics
datos={"receptor_done":0,"receptor_mode":None,"action":0,"mode":None,"mensaje":None,"codigo":None,"codigo_receptor":None,"archivo":None}
physics_thread = threading.Thread(target=loopphysics, args=(datos,), daemon=True)
physics_thread.start()
gui.start_gui(datos)