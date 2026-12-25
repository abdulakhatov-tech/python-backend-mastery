# Try Except

### Exception - An event that interrupts the flow of a program (ZeroDivisionError, TypeError, ValueError)

try -> except -> finally

```python
try:
    # Try some code
    print("Pizza")
except Exception:
    # Handle an Exception
    print("Error")
finally:
    # Do some clean up
    print("Finally")

# Output:
# Pizza
# Finally
```

## Amaliyot

```python
try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong!")
    
# Hello
# Nothing went wrong!
```

```python
x = 'Hello'

if not type(x) is int:
    raise TypeError("Only integers are allowed")
```

```python
try:
    # print(1/0)
    # print('123' + 2)
    int('pizza')
except ZeroDivisionError:
    print("Number can't be divided by Zero!")
except TypeError:
    print('Type Error')
except ValueError:
    print("Value Error")
finally:
    print('Finally')

# Output:
# Value Error
# Finally
```

```python
try:
    number = int(input('Enter a number: '))

    print(1/number)
    print('123' + number)
except ZeroDivisionError:
    print("You can't divide by zero IDIOT!")
except ValueError:
    print("Enter only numbers please!")
except TypeError:
    print("Incorrect typed values!")
except Exception as error:
    print(f"Something went wrong! {error}")
finally:
    print('Do some cleanup here')
    
# Enter a number: 10
# 0.1
# Incorrect typed values!
# Do some cleanup here
```

```python
import requests

try:
    response = requests.get('https://api.github.com/users/octocat', timeout=5)
    response.raise_for_status() # Raise error if status is not 200

    data = response.json()
    print("Username:", data['login'])
    print("Followers:", data['followers'])
    print(data)

except requests.ConnectionError:
    print('❌ No internet connection!')

except requests.Timeout:
    print('❌ Request timed out! Server is slow.')

except requests.HTTPError as error:
    print(f"❌ HTTP Error: {error}")

except Exception as error:
    print(f"❌ Unexpected error: {error}")

finally:
    print('API request finished')
```


![Quiz Test](images/image.png)