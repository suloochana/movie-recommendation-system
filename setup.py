from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()



AUTHOR = 'Sulochana'
SRC_REPO = "src"
LIST_OF_REQUIREMENTS = ['streamlit']

setup(
    name=SRC_REPO,
    version='0.1.0',
    author=AUTHOR,
    author_email='sulochanadananjani10@gmail.com',
    description='A small example package for movie recommendation system',
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=[SRC_REPO],
    python_requires='>=3.7',
    install_requires=LIST_OF_REQUIREMENTS
)