# (Embedded) C/C++ cheat sheet

1. [Types](#Types)
1. [Pointer & references](#Pointer--references)
1. [`struct`](#struct)
1. [`extern`](#extern)
1. [Linkage](#Linkage)
----------------------

# Types

For peripheral access use `volatile` for register definitions in order to assure the compiler generates the access
correctly.

# Pointer & references

* `*a`
    * In declarations: "pointer to `a`"
    * In expressions: "contents of `a`"
* `&a`
    * In declarations: "reference to `a`"
    * In expressions: "address of `a`"

## `const` references
Pass by reference (to avoid copying big objects) but assure that it will not be changed.

```c++
void sort(const vector<int>& a);
```

# `struct`

## Define a `struct`:

```c
struct myStruct {
    unsigned long DATA;
    unsigned long FLAG;
};
```

Declare a `struct` variable named `var`:

```c
struct myStruct var;
```

Use `struct myStruct` as a type:

1. `typedef struct myStruct UART_TypeDef` ("define `UART_TypeDef` as the type name for `struct myStruct`")
2. `typedef struct myStruct { ... } UART_TypeDef;` (same as above)


Same as **anonymous** `struct`:

```c
typedef struct { 
    <...>
} UART_TypeDef;
```

## Access a `struct`

Through a pointer (**dot** operator):

```c
UART_TypeDef *ptr_uart

// Assign an address of a struct to the pointer
// &addr = 0x40000000 (struct named `addr` at add address 0x40000000)
ptr_uart = &addr;
// or
ptr_uart = 0x40000000;

// Assign a value
ptr_uart.DATA = 40;
```

Directly (**arrow**/membership operator):

```c
// Assign address to pointer explicitely
#define UART0 ((UART_TypeDef *) 0x40000000)

// Assign a value
UART0->DATA = 40;
```

# `extern`
Tells the compiler that the function or variable is defined somewhere else (=> external linkage). Thus, `extern` extends the visibility to a *global scope* of those variables/functions.

```c++
// aVar is global now
extern int aVar;
```

**`extern "C"` & `extern "C++"`:**
Means that C/C++ linkage will be used.

* `extern "C"`: do **not** mangle names in C++ code (when omitted the ISR possibly cannot find the compiled function name due to name mangling (for example `extern "C" void SystemInit(void);`)
* `extern "C++": do name mangling in C code (use C++ features in C code)

```c++
extern "C" {
// Use C linkage for these functions
void func1();
void func2();
}

// or

extern "C" void func3();

// or
// To use C++ features (namespaces) in C code
extern "C++" void func4(const std::string &);
```

Due to the possibility of overloading functions in C++, C++ modifies the function names (adds argument type information in the name for linkage) during the compilation process to keep function names unique. This is not done with C code.

# Linkage
## Weak linkage
Say you want to create some kind of framework containing some stubs. You want the user to later define this function without modifying the code of your framework (obviously).

`weak_func.c`:
```c++
__WEAK int func(){
    return 1;
}
```
-----------------------
This function is called in `main.c`:
```c++
int func();

int main(){
    func();
    while(1);
}
```

The user adds in a *new file* his implementation of the function ("strong" function) - so he "overwrites" the stub:


`func.c`:
```c++
int func(){
// user implementation
return aValue;
}
```

Normally you would get a linker error since you have defined `func()` multiple times. `__WEAK` prevents that by throwing away the as `__WEAK` defined function.

-> For GCC it is `__attribute__((weak))` instead of `__WEAK`
