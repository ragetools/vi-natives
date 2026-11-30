---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _ACTIVATE_SCRIPT_AREA

```c
// 0x4C47CBFF01301B5A
void _ACTIVATE_SCRIPT_AREA(int area);
```

## Parameters
* **area**:

## Research
```json
{
 "rva": "0x03C18720",
 "calls": 161,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Script area lookup, adds an empty extension of type 0xd if missing and refreshes the area's registries; 0x5620AB87 removes it; scripts pass _TAG_GET_AREA results at mission stages. | blind second reading: _ACTIVATE_SCRIPT_AREA"
}
```
