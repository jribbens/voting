"""voting setuptools information."""

import setuptools


setuptools.setup(
    name="voting",
    version="0.0.1",
    description="UKVoting web systems",
    author="Jon Ribbens",
    author_email="jon-voting@unequivocal.eu",
    url="https://github.com/jribbens/voting",
    license="MIT-Modern-Variant",
    py_modules=["voting"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Framework :: Django :: 6.1",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3 :: Only",
    ],
    install_requires=[
        "Django<7",
        "dnspython<3",
        "standard-nntplib",
    ]
)
