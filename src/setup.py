from setuptools import setup, find_packages

setup(
    name="near-nft-py",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "near-api-py",
        "httpx",
        "pydantic",
        "ed25519"
    ],
    author="NEAR Developer",
    author_email="developer@near.org",
    description="Python package for NEAR Protocol NFT operations",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/near/near-nft-py",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)