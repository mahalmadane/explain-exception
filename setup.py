from setuptools import setup, find_packages

setup(
    name="explain_exception",
    version="0.1.3",
    author="Mahalmadane Mahamane Toure dit Abba_king_1",
    author_email="touremahalmadane250@gmail.com",
    description="Explains Python errors in clear English for beginners.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.8",
)
