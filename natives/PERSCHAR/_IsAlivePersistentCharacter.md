---
ns: PERSCHAR
aliases: ["_IS_AMBIENT_CHARACTER_AVAILABLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ALIVE_PERSISTENT_CHARACTER

```c
// 0x941D764977A4B9B6
BOOL _IS_ALIVE_PERSISTENT_CHARACTER(Hash perscharHash);
```

## Parameters
* **perscharHash**:

## Return value

## Research
```json
{
 "rva": "0x04BCF330",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Hash lookup of persistent character info returning the inverse of a flag byte at +0x1a0; script gates a guard perschar query on it. | third blind reading agrees: _IS_ALIVE_PERSISTENT_CHARACTER"
}
```
