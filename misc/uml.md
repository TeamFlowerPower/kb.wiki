# UML
## CLass diagram
### Class diagrams and common meanings in programming

| Type           | Relation             | Implementation                                                                                                                                                                                                              | UML                                                                                                                                            |
| -------------- | -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Association    | knows a              | Contains a <ins>pointer or reference</ins> to another object.                                                                                                                                                               | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/directed-association.png" height="250px"> </div>   |
|                |                      | Undirected usually means: It has not been decided whether the association is directed or the association is bidirectional (can call each other).                                                                            | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/undirected-association.png" height="250px"> </div> |
| Dependency     | uses (temporarily) a | The independent class is a  <ins>parameter variable</ins> or a <ins>local variable of a method</ins> of the dependent class.                                                                                                | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/dependency.png" height="250px"> </div>             |
| Aggregation    | has a                | A class is a <ins>collection or container of other classes</ins>. The contained classes do **not** have a **strong life cycle dependency** on the container(-class) -> if the container is destroyed, its contents are not. | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/aggregation.png" height="250px"> </div>            |
|                | is entirely made of  | Association differs from aggregation only in that it does not imply any containment.                                                                                                                                        |                                                                                                                                                |
| Composition    | has a                | = stronger form of aggregation. If the container is destroyed, its contents are also destroyed.                                                                                                                             | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/composition.png" height="250px"> </div>            |
| Inheritance    | is a                 | A class is derived from another class.                                                                                                                                                                                      | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/inheritance+interface.png" height="750px"> </div>  |
| Class template | is a                 | Template classes mean generic classes.                                                                                                                                                                                      | <div align="center"> <img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/template.png" height="250px"> </div>               |

<img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/class-example.png" width="1000px">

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
<img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/multiplicity.png" style="background-color:Grey;" width="500px">

* `multiplicity`
    * `*`: 0, 1, or more
    * `1`: exactly this number
    * `4..8`: range (inclusive)
    * `5..*`: range (5 or more)


## Object diagram
Object (here: `BrokenPencil`) of a certain class (here: `Junk`):
<img src="https://github.com/TeamFlowerPower/kb/blob/master/images/uml/objectInstance.png" height="170px">

## Further Reading
* [Allen Holub’s UML Quick Reference](https://holub.com/uml/) - good overview
* [Design and UML Class Diagrams](https://courses.cs.washington.edu/courses/cse403/11sp/lectures/lecture08-uml1.pdf)
* [UML Class Diagram Explained With C++ samples](https://cppcodetips.wordpress.com/2013/12/23/uml-class-diagram-explained-with-c-samples/)
