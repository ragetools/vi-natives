---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _GET_PED_FLAG

```c
// 0x25561F473062A7F5
BOOL _GET_PED_FLAG(Ped p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x04BCC640",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Tests bit flag in either bitmask at +0x2f0/+0x2f4 of ped component type 0x20; scripts call 0x1EA21DD31BB8EA95(ped, 3, 0, 0) when it is set, i.e. its setter. Which flag set is not known. | blind second reading: _GET_PED_FLAG_STATE"
}
```
