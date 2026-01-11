import setuptools

# Read the long description from Readme.md
with open("Readme.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read the requirements from Requirements.txt
with open("Requirements.txt", "r", encoding="utf-8") as fh:
    requirements = fh.read().splitlines()

setuptools.setup(
    name='preprocess_talkie', # Use this name when importing
    version='0.0.1',
    author='Pranjal',
    author_email='pranjalmay2005@gmail.com',
    description='This is a text preprocessing package',
    long_description=long_description,
    long_description_content_type='text/markdown',
    packages=setuptools.find_packages(),
    include_package_data=True, # Required to include JSON data
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=requirements, # Uncommented to fix missing dependencies
)