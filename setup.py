# '''it is important in every project to write version authen and etc'''
# '''The setup.py is essential part of packaging and distributing Python
# Projects.it is used to set up tools, (or dis until in 
# older Python version) to define the configuration of your project, 
# such as its metadata dependities, and more'''

from setuptools import find_packages,setup
#use of find_packages==What is the role of find packages? 
# First, it will scan the entire folder. Enter the project folder.
# Wherever it finds `__init__.py`, it takes that parent folder to process.
from typing import List
def get_requirements()->List[str]:
    '''
    this function return list of requirements
    '''
    requirement_lst:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
            # read lines from the file
            lines=file.readlines()
            # process each line
            for line in lines:
                requirement=line.strip()
                # ignore all spaces and -e.
                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("file is not found")
        
    return requirement_lst
# print(get_requirements())

setup(
    name="Network Security",
    version="0.0.1",author_email="ram@gmail.com",
    author="ram",
    packages=find_packages(),
    install_requires=get_requirements()
)
    