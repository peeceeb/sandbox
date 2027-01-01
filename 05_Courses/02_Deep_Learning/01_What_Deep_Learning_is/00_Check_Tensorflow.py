import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"   # hide start-up info and warning lines

import sys
import tensorflow as tf
import keras

print("Python    ", sys.version.split()[0])
print("tensorflow", tf.__version__)
print("keras     ", keras.__version__)
print("GPUs      ", tf.config.list_physical_devices("GPU"))
print("a sum     ", float(tf.reduce_sum(tf.ones((2, 3)))))