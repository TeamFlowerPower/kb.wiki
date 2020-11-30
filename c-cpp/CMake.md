# [WIP] CMake
```text
 .
 |-- CMakeLists.txt
 |-- build
 |-- include
 |   \-- MyClassh
 \-- src
     |-- MyClasscpp
     \-- mainapp.cpp
 ```

CMakeLists.txt:

Set min required CMake version and store it in the variable `VERSION`:
```cmake
cmake_minimum_required(VERSION 2.8.9)
```

**Set a [`project`](https://cmake.org/cmake/help/latest/command/project.html) name.** -> The following variables get set with this name:
* `PROJECT_NAME`
* `CMAKE_PROJECT_NAME`: only reachable in the *top level* `CMakeLists.txt`
```cmake
project(my-project)
```

**Make *headers* visible to the project:**
```cmake
include_directories(include)
```

**Make *sources* visible to the project:**
You can use [`set()`](https://cmake.org/cmake/help/latest/command/set.html?highlight=set) or `file(GLOB SOURCES "src/*.cpp")`. [`file`](https://cmake.org/cmake/help/latest/command/file.html?highlight=file#filesystem) allows also recursive search with `GLOB_RECURSE` (instead of `GLOB`).
```cmake
# set(SOURCES src/mainapp.cpp src/Student.cpp)

# OR

# Use globbing to add source files additions which are aded to the variable SOURCES
file(GLOB SOURCES "src/*.cpp")
```

**Set a name for the executable ([`add_executable`](https://cmake.org/cmake/help/latest/command/add_executable.html?highlight=add_executable)):** This is the name of the binary (executable) being created.
```cmake
add_executable(testStudent ${SOURCES})
# TODO: how would it look like without the variable ${SOURCES}? -> add it explicitely
```

For a [**library**](https://cmake.org/cmake/help/latest/command/add_library.html?highlight=add_library) instead it would be:
```cmake
add_library(testStudent SHARED ${SOURCES})
```

TODO: explain the differences (maybe also regarding licences) between those options:

Options are:
* `SHARED`
* `STATIC`
* `MODULE`


**Add parts as library**

```cmake
set(INCLUDES_MYLIB
    # Include directories containing the header files
    ${CMAKE_CURRENT_SOURCE_DIR}/src/
)
set(SOURCES_MYLIB
    # Only source files have to be specified on a file basis
    ${CMAKE_CURRENT_SOURCE_DIR}/src/MyClass.cpp
    ${CMAKE_CURRENT_SOURCE_DIR}/src/AnotherClass.cpp
)

add_library(myLibName STATIC ${SOURCES_MYLIB} ${INCLUDES_MYLIB})
target_include_directories(myLibName PUBLIC ${INCLUDES_MYLIB})
target_link_libraries(myLibName PUBLIC someLib)
target_link_libraries(myLibName PUBLIC mainexec::anotherLocalLib)
# You can set aliases too
add_library(mainexec::mylib ALIAS myLibName)
```


**Add sub-`CMakeLists.txt`**

You can nest `CMakeLists.txt`. In order to do that add a `add_subdirectory(${CMAKE_CURRENT_SOURCE_DIR}/subfolder/)` which contains another `CMakeLists.txt`

