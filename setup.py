from setuptools import setup, find_packages

setup(
    name="HikserserveClient",
    version="0.1.0",
    author="Your Name",
    author_email="your_email@example.com",
    description="A brief description of your project",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/your_project_name",
    packages=find_packages(),
    install_requires=[
        # List your project dependencies here
        #"dependency1",
        #"dependency2",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)