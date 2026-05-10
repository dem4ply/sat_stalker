#!/usr/bin/env python
# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

with open('README.rst') as readme_file:
    readme = readme_file.read()

with open('HISTORY.rst') as history_file:
    history = history_file.read()

requirements = []

setup(
    author="dem4ply",
    author_email='dem4ply@gmail.com',
    classifiers=[
        'Development Status :: 2 - Pre-Alpha',
        'Intended Audience :: Developers',
        'License :: Public Domain',
        'Natural Language :: English',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
    ],
    description="paquete de python para generar citas de sat usando selenium",
    entry_points={
        'console_scripts': [
            'sat_stalker=sat_stalker.cli:main',
        ],
    },
    install_requires=requirements,
    license="WTFPL",
    long_description=readme + '\n\n' + history,
    include_package_data=True,
    keywords='sat_stalker',
    name='sat_stalker',
    packages=find_packages(include=['sat_stalker', 'sat_stalker.*']),
    url='https://github.com/dem4ply/sat_stalker',
    version='0.0.1',
    zip_safe=False,
)
