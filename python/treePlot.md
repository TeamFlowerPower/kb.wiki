# Tree plot

Tree plot prints nested lists as a nice tree plot.

```python3
testInput = ['a', 'a', 'a', ['b', 'b', 'b', 'b'], 'a', ['b', ['c', ['d', ['e'] ] ] ] ]
```

Tree plot class:

```python3
class TreePlot:
	"""
	usage:
	>>> TreePlot(nestedListsOfLists)
	--> plots tree of `nestedListsOfLists`s structure
	"""
	depth = int(0)

	def __init__(self, inputList):
		self._plot(inputList)

	def _plot(self, inputList):
		for item in inputList:
			if isinstance(item, list):
				self.depth += 1
				self._plot(item)
				#self._plot(item)
			else:
				print("".rjust(self.depth + 1, '+'), "-", item)
		self.depth -= 1
```
