---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _REGISTER_SCRIPT_AREA

```c
// 0x22AC0B6AFDE085CC
BOOL _REGISTER_SCRIPT_AREA(int area);
```

## Parameters
* **area**:

## Return value

## Research
```json
{
 "rva": "0x03C106B0",
 "calls": 102,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Appends the int to a unique growable list at manager 0x1492c7410+0xB0, returning FALSE if already present; scripts pass SCRIPT._TAG_GET_AREA results right after _ATTACH_SCRIPT_AREA_TO_ENTITY. | blind second reading: _REGISTER_SCRIPT_AREA"
}
```
