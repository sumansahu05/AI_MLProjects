
from setuptools import find_packages, setup

def get_requirements(file_path: str) -> list[str]:
    """
    Read project dependencies from requirements.txt
    """
    requirements = []

    with open(file_path, "r") as file_obj:
        requirements = file_obj.readlines()

    requirements = [req.strip() for req in requirements if req.strip()]

    if "-e ." in requirements:
        requirements.remove("-e .")

    return requirements


setup(
    name="KN_Student_Project",
    version="0.0.1",
    author="Suman",
    author_email="sumansahu9165@gmail.com",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=get_requirements("requirements.txt"),
)
