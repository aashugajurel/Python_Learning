# Python also provides contextmanager to create context managers using generators.

from contextlib import contextmanager

@contextmanager

def my_context():

    print("Starting")

    try:
        yield
    finally:
        print("Cleaning up")


with my_context():
    print("Inside context")