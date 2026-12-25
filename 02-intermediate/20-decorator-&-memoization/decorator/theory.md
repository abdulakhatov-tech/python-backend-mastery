# Decorator

**Decorator** - funksiyani argument sifatida olib, uning o'zgartirilgan nusxasini qaytaruvchi funksiya. Decorator bevosita funksiyani o'zgartirmasdan, undan oldin va keyin ishlaydigan kodlar qo'shish imkonini beradi.

Quyidagicha closure yasab olaylik:

```python
def deco(f):
    def g(*args, **kwargs):
        return f(*args, **kwargs)
    return g

def func(x)
    return 2 * x

func = deco(func)
func(2) # 4
```

Bunda tashqi funksiya **deco** argument sifatida **f** ni oladi va uning ichidagi **g** funksiya **closure**  sifatida e'lon qilinadi.

Biz **func** deb nomlangan funksiya yaratib uni **deco** ga argument qilib beramiz. Hamda **closure** ni ishlatish uchun uni yana **func** deb nomlangan o’zgaruvchiga tenglaymiz. 

Shunda **deco func** ni **argument** sifatida olyabdi va o’zini **closure** ini yana **func** ga tenglayabdi.

Bu holda biz **func deco tomonidan decoratsita qilingan** yoki **deco - func ning decoratori** deb aytamiz.

![Decorated function](../images/image.png)

![Decoration](../images/image-1.png)

**Biz decoratordan foydalanib funksiyani o’zini o’zgartirmasdan, undan oldin va keyin ishlashi kerak bo’lgan kodlar bilan to’ldira olamiz.**

```python
def deco(f):
    def g(*args, **kwargs):
        print("by Islom ", f.__name__)
        return f(*args, **kwargs)
    return g

def func(x):
    return 2*x

func = deco(func)
func(2)
```

## Amaliyot

Authentication Decorator

```python
current_user = None

def login_user(username):
    global current_user

    current_user = username
    print(f"✅ {username} logged in successfully!\n")

# Auth decorator
def auth(func):
    def wrapper(*args, **kwargs):
        if current_user is None:
            print("❌ Access Denied! Please login first.")
        else:
            print(f"Authenticated as {current_user}")
            return func(*args, **kwargs)

    return wrapper

@auth
def view_dashboard():
    print("📊 Welcome to you secret dashboard!")
    print("Here is your private data... \n")

@auth
def make_payment(amount):
    print(f"Payment of ${amount} processed successfully\n")

print("==== Test 1: Not Logged In ====")
view_dashboard()
make_payment(500)

print("==== Test 2: After Login ====")
login_user("Alice")

view_dashboard()
make_payment(500)
```