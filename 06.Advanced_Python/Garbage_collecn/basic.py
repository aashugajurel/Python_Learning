# Garbage collection is the process of identifying and removing objects that are no longer needed.

import gc 
print(gc.isenabled()) # checks whether automatic cyclic garbage collection is enabled.
gc.collect()    #requests a garbage collection.