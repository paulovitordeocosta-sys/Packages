from setuptools import setup, find_packages

setup(
    name='image_processing_package',
    version='0.1.0',
    packages=find_packages(),
    description='Um pacote para processar e comparar imagens',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Paulo Vitor',
    author_email='paulovvitordeocosta@gmail.com',
    url='https://github.com/seuusuario/image_processing_package',
    install_requires=['numpy', 'scikit-image'],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
    ],
)