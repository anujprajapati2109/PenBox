from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="penbox",
    version="2.0.0",
    author="PenBox Team",
    author_email="contact@penbox.dev",
    description="A comprehensive penetration testing and reconnaissance toolkit",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/penbox",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Information Technology",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Security",
        "Topic :: System :: Networking",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyQt6>=6.0.0",
        "requests>=2.25.0",
        "urllib3>=1.26.0",
    ],
    entry_points={
        "console_scripts": [
            "penbox=anujscan.cli:main",
            "penbox-gui=anujscan.gui_multitab:launch_gui",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)