from setuptools import find_packages, setup
from typing import List


def get_requiremnts(file_path:str)->list[str]:
    '''
    this function will return the list of requirements
    '''
    Hypen__e_dot = '-e .'
    requirements = []
    with open(file_path) as file:
        requirements = file.readlines()
        requirements = [req.replace("\n", " ") for req in requirements]

        if Hypen__e_dot in requirements: # to remove the local package installation trigger from requirements
            requirements.remove(Hypen__e_dot)

    return requirements


setup(
    name="ml_project",
    version="0.0.1",
    author='Naveen',
    author_email='navmittal12@gmail.com',
    packages=find_packages(),
    install_requires=get_requiremnts('requirements.txt')
)