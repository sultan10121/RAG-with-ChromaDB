import os
import shutil


def clear_database():

    if os.path.exists("chroma_db"):
        shutil.rmtree("chroma_db")