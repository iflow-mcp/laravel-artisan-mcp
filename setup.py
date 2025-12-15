from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="laravel-artisan-mcp",
    version="1.0.0",
    author="Laravel Artisan MCP Team",
    author_email="info@example.com",
    description="Laravel Artisan MCP Server",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/iflow-mcp/laravel-artisan-mcp",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
    install_requires=[
        "mcp[cli]>=1.5.0",
    ],
    entry_points={
        "console_scripts": [
            "laravel-artisan-mcp=artisan_mcp_server:main",
        ],
    },
)