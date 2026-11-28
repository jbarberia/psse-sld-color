from setuptools import find_packages, setup


setup(
    name="psse-sld-color",
    version="0.1.0",
    description="Tools for coloring and exploring PSSE single-line diagrams",
    packages=find_packages(exclude=("tests", "tests.*")),
    python_requires=">=2.7",
    classifiers=[
        "Programming Language :: Python :: 2.7",
        "Programming Language :: Python :: 3",
    ],
)
