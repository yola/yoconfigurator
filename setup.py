#!/usr/bin/env python
from setuptools import setup, find_packages


setup(
    name='yoconfigurator',
    description='Build configuration for deployable apps',
    author='Yola',
    author_email='engineers@yola.com',
    license='MIT (Expat)',
    url='https://github.com/yola/yoconfigurator',
    version='1.0.0',
    packages=find_packages(),
    scripts=['bin/configurator.py'],
    classifiers=[
        'Development Status :: 4 - Beta',
        'Environment :: Console',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Natural Language :: English',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Topic :: Utilities',
    ]
)
