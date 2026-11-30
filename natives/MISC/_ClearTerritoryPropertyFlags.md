---
ns: MISC
aliases: ["_CLEAR_GLOBAL_TERRITORY_PROPERTY_FLAGS"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_TERRITORY_PROPERTY_FLAGS

```c
// 0xC907A21587638C98
void _CLEAR_TERRITORY_PROPERTY_FLAGS(int mask);
```

## Parameters
* **mask**:

## Research
```json
{
 "rva": "0x03C06520",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(mask): clears the mask bits of global word 0x147bd1c98 (the territory property word) and posts event 0x253 when it changed. shared.cs wrappers call it with 1 and 2. | blind second reading: _CLEAR_TERRITORY_DEFAULT_FLAGS"
}
```
