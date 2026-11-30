---
ns: PERSCHAR
aliases: ["_IS_AMBIENT_CHARACTER_ENABLED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_ALLOWED_PERSISTENT_CHARACTER

```c
// 0xDC5C6EEADB8B5D41
BOOL _IS_ALLOWED_PERSISTENT_CHARACTER(int perscharHash);
```

## Parameters
* **perscharHash**:

## Return value

## Research
```json
{
 "rva": "0x04BCF390",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Same lookup as sibling, inverse of flag byte at +0x1a2; used as a negated gate in a script virtual method. | third blind reading agrees: _IS_ALLOWED_PERSISTENT_CHARACTER"
}
```
