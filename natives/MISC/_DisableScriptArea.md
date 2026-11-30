---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _DISABLE_SCRIPT_AREA

```c
// 0xED7D18ACFB48139F
void _DISABLE_SCRIPT_AREA(int area);
```

## Parameters
* **area**:

## Research
```json
{
 "rva": "0x03C18D60",
 "calls": 26,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Inserts the area id into a hash set that area processing tests to skip an area; first insert sets a global flag; scripts call it on a mission's area ids and _GET_SCRIPT_AREA_FROM_NAME_HASH results. | blind second reading: _DISABLE_SCRIPT_AREA"
}
```
