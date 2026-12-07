# Numbers

Type the following variables into the REPL.

```python
a = 12
b = 5
c = 0.6
d = 17.1
```

You can start the REPL by typing `python` at the command line prompt. Then type the input at the Python prompt, like this:

<img src="img/repl.png" alt="" width=609 height=120 title="Python REPL"></img>

Read through the following expressions and predict the _value_ and _data type_ of each one - e.g. is it a string, an integer, a float?

Justify your prediction and then use Python to check if you were correct. You can use the `type` command to help: eg:

```python
type(a * b)
```

Make sure you understand why you got the results you did and investigate any that surprised you. You can use the [Python documentation](https://docs.python.org/3/).
[Speedsheet](https://speedsheet.io/s/python) for Python is also useful for quick reference.

A:

```python
a * b
```

B:

```python
b * c
```

C:

```python
b + c
```

D:

```python
d - a
```

E:

```python
a % b
```

F:

```python
a % 5.0
```

G:

```python
b**2
```

H:

```python
a + b
```

I:

```python
b / a
```

J:

```python
a // b
```

K:

```python
len('northcoders') + b
```

# Strings

In the Python REPL, create the following string variables:

```bash
>>> tutor = 'david john bartlett'

>>> title = 'Mr'

>>> job_title = "Senior Tutor"

```

You can see what _methods_ are available for strings in the [documentation](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str)
but you might find it easier to check out [SpeedSheet](https://speedsheet.io/s/python?q=strings-only#T7xJ). Use _string methods_ to create:

A. A new variable called `shouty_name` with value `DAVID JOHN BARTLETT`

B. A new variable called `low_key_title` with value `mr`

C. A new variable called `low_key_job_title` with value `senior tutor`

D. A new variable called `low_key_full_honours` with value `mr david john bartlett senior tutor`

For getting _parts_ of strings, check out [substrings and slicing](https://speedsheet.io/s/python?q=strings-only#nXRd)

Then try to create:

E: A new variable called `first_name` with value `david`

F: A new variable called `surname` with value `bartlett`

G: A new variable called `middle_name` with value `john`

H: A new variable called `full_honours` with value `Mr David John Bartlett, Senior Tutor`. (Note the comma!)

Note: it's easy to create brand new variables by just typing them in. For example:

```python
shouty_name = 'DAVID JOHN BARTLETT'
```

Please do not do this. The purpose of this exercise is to **create new variables from the original ones**.

# Booleans

Read through the following expressions and predict the value and data type of each one.

Justify your prediction and then type them into the Python REPL to check if you were correct.

Make sure you understand why you got the results you did and investigate any that surprise you.

A:

```
30 > 12
```

B:

```
4 < 4
```

C:

```
12 == '12'
```

D:

```
7 < 7.0
```

E:

```
1 == True
```

F:

```
0.9 < True
```

G:

```
14 > 5 and len('tree') == 8/2
```

H:

```
3 and 4
```

I:

```
3 and 0
```

J:

```
0 and 3
```

K:

```
3 > 4 or 5 > 2
```

L:

```
5 or 0.7
```

M:

```
5 > 10 or 4
```

N:

```
not 10 > 5
```

O:

```
not 10 < 5
```

P:

```
not 3
```

Results:
>>> a = 12
... b = 5
... c = 0.6
... d = 17.1
... 
>>> a * b
60
>>> type(a * b)
<class 'int'>
>>> b * c
3.0
>>> type(b * c)
<class 'float'>
>>> b + c
5.6
>>> type(b + c)
<class 'float'>
>>> d - a
5.100000000000001
>>> type(d - a)
<class 'float'>
>>> a % b
2
>>> type(a % b)
<class 'int'>
>>> a % 5.0
2.0
>>> type(a % b)
<class 'int'>
>>> a % 5.0
2.0
>>> type(a % 5.0)
<class 'float'>
>>> b**2
25
>>> type(b**2)
<class 'int'>
>>> a + b
17
>>> type(a + b)
<class 'int'>
>>> b / a
0.4166666666666667
>>> type(a + b)
<class 'int'>
>>> b / a
0.4166666666666667
>>> type(b / a)
<class 'float'>
>>> a // b
2
>>> type(a // b)
<class 'int'>
>>> len('northcoders') + b
16
>>> type(len('northcoders') + b)
<class 'int'>
>>> tutor = 'david john bartlett'
>>> title = 'Mr'
>>> job_title = 'Senior Tutor'
>>> shouty_name = tutor.upper()
>>> shouty_name
'DAVID JOHN BARTLETT'
>>> low_key_title = title.lower()
>>> low_key_title
'mr'
>>> low_key_job_title = job_title.lower()
>>> low_key_job_title
'senior tutor'
>>> low_key_full_honours = low_key_title + ' ' + tutor + ' ' + low_key_job_title
>>> low_key_full_honours
'mr david john bartlett senior tutor'
>>> first_name = tutor[:5]
>>> first_name
'david'
>>> surname = tutor[11:]
>>> surname
'bartlett'
>>> middle_name = tutor[6:10]
>>> middle_name
'john'
>>> full_honours = title + ' ' + totor.title() ', ' + job_title
  File "<python-input-46>", line 1
    full_honours = title + ' ' + totor.title() ', ' + job_title
                                               ^^^^
SyntaxError: invalid syntax
>>> full_honours = title + ' ' + totor.title() ' ' + job_title
  File "<python-input-47>", line 1
    full_honours = title + ' ' + totor.title() ' ' + job_title
                                               ^^^
SyntaxError: invalid syntax
>>> full_honours = title + ' ' + totor.title() ' , ' + job_title
  File "<python-input-48>", line 1
    full_honours = title + ' ' + totor.title() ' , ' + job_title
                                               ^^^^^
SyntaxError: invalid syntax
>>> full_honours = title + ' ' + tutor.title() + ', ' + job_title
>>> full_honours
'Mr David John Bartlett, Senior Tutor'
>>> 
[3]+  Stopped                    python3
