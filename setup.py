"""
Setup configuration for Mailer package.
"""

from setuptools import setup, find_packages

setup(
    name='mailer',
    version='1.0.0',
    description='Email list management system',
    author='GitHub Copilot',
    packages=find_packages(exclude=['tests']),
    python_requires='>=3.9',
    install_requires=[
        'Flask>=2.3.0',
    ],
    extras_require={
        'dev': [
            'pytest>=7.0',
            'pytest-cov>=4.0',
            'pytest-mock>=3.10',
            'pytest-flask>=1.2',
            'black>=23.0',
            'flake8>=5.0',
        ]
    },
    entry_points={
        'console_scripts': [
            'mailer=main:main',
        ]
    }
)
