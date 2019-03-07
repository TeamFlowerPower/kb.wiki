# (Embedded) C/C++ cheat sheet

## Types

For peripheral access use `volatile` for register definitions in order to assure the compiler generates the access
correctly.

## Pointer & references

* `*a`
    * In declarations: "pointer to `a`"
    * In expressions: "contents of `a`"
* `&a`
    * In declarations: "reference to `a`"
    * In expressions: "address of `a`"

### `const` references
Pass by reference (to avoid copying big objects) but assure that it will not be changed.

```c++
void sort(const vector<int>& a);
```

## `struct`s

### Define a `struct`:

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

### Access a `struct`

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
