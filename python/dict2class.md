Converts a dictionary (for example previously dumped and loaded from a JSON file) to a corresponding class (like a struct)


```python3
def __Dict2Class__(dict) :
	"""
	Converts a dictionary to a corresponding class (like a struct)
	:param dict: dictionary (tree)
	:return: class
	"""
	class classInit :
		def __init__(self, dict):
			for name, val in dict.items() :
				setattr(self, name, val)
 	return classInit(dict)
	
	def _dict2class(self):
		class classInit:
			def __init__(self, dict):
				for name, val in dict.items():
					setattr(self, name, val)
 		return classInit(dict)
```
