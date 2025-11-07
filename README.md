# Using pyRamanmetrix

Minimal example of using RAMANMETRIX as a python package.
https://docs.ramanmetrix.eu/documentation/Tools.html#python-module-pyramanmetrix

## Prerequisites

- RAMANMETRIX (with a valid license) must be installed on the same computer.
- **python 3.10**

## Usage

Install dependencies using windows command line `cmd.exe` to the used python environment:
```shell
pip install -r "%LOCALAPPDATA%\Programs\RAMANMETRIX\server\requirements.txt"
```

In python script append location of pyRamanmetrix to PATH
```python

import sys
import os
 
sys.path.append(os.path.normpath(os.path.join(
    os.getenv("LOCALAPPDATA"), r"Programs\RAMANMETRIX\server")))
```

Import pyRamanmetrix as a package
```python
import pyRamanmetrix
```
