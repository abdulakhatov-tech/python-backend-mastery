# Module and Package

**Module** - a file containing code you want to include in your program

use **'import'** to include a module (built-in or your own)

useful to break up a large program reuseable seperate files

```python
print(help('modules'))
```

```python
import math
import math as m
from math import pi
from math import e

print(math.pi)
print(m.pi)
print(pi)
print(e)
```

```python
import example

result = example.pi
result = example.square(3)
result = example.cube(3)
result = example.circumference(3)
result = example.area(3)

print(result)
```