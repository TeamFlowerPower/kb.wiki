# UML
Diagram types and short description of each:
<div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/uml-diagram-types.png" height="600px"> </div>



## Class diagram
### Class diagrams and common meanings in programming

| Type           | Relation             | Implementation                                                                                                                                                                                                              | UML                                                                                                                                          |
| -------------- | -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Association    | knows a              | Contains a <ins>pointer or reference</ins> to another object.                                                                                                                                                               | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/directed-association.png" width="auto"> </div>   |
|                |                      | Undirected usually means: It has not been decided whether the association is directed or the association is bidirectional (can call each other).                                                                            | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/undirected-association.png" width="auto"> </div> |
| Dependency     | uses (temporarily) a | The independent class is a  <ins>parameter variable</ins> or a <ins>local variable of a method</ins> of the dependent class.                                                                                                | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/dependency.png" width="auto"> </div>             |
| Aggregation    | has a                | A class is a <ins>collection or container of other classes</ins>. The contained classes do **not** have a **strong life cycle dependency** on the container(-class) -> if the container is destroyed, its contents are not. | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/aggregation.png" width="auto"> </div>            |
|                | is entirely made of  | Association differs from aggregation only in that it does not imply any containment.                                                                                                                                        |                                                                                                                                              |
| Composition    | has a                | = stronger form of aggregation. If the container is destroyed, its contents are also destroyed.                                                                                                                             | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/composition.png" width="auto"> </div>            |
| Inheritance    | is a                 | A class is derived from another class.                                                                                                                                                                                      | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/inheritance+interface.png" width="auto"> </div>  |
| Class template | is a                 | Template classes mean generic classes.                                                                                                                                                                                      | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/template.png" width="45%"> </div>                |

---

<div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/class-example.png" height="450px"> </div>

<br>

* `void` return type can be omitted
* Arrows are sometimes optional like in aggregation, composition, ...
    * The worded relation refers to the direction the arrow would go (`A --> B`; `A` knows a `B`)
* Relationship grouping
    * Association
        * Dependency
        * Aggregation
        * Composition
    * Generalisation
        * Inheritance
        * Template class
        * Interface

### Multiplicity
<div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/multiplicity.png" width="600px"> </div>

<br>

* `multiplicity`
    * `*`: 0, 1, or more
    * `1`: exactly this number
    * `4..8`: range (inclusive)
    * `5..*`: range (5 or more)


## Activity diagram
Object (here: `BrokenPencil`) of a certain class (here: `Junk`):

<div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/objectInstance.png" height="50px"> </div>

See `BrokenPencil` as an instance of `Junk`.

### Loops
Possibilities via:
1. decision node
2. loop block

### Decision nodes and guards


## Further Reading
* [Activity diagrams - good and detailed overview](https://www.sparxsystems.eu/resources/project-development-with-uml-and-ea/activity-diagram)
* [Allen Holub’s UML Quick Reference](https://holub.com/uml/) - good overview
* [Design and UML Class Diagrams](https://courses.cs.washington.edu/courses/cse403/11sp/lectures/lecture08-uml1.pdf)
* [UML Class Diagram Explained With C++ samples](https://cppcodetips.wordpress.com/2013/12/23/uml-class-diagram-explained-with-c-samples/)
