---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _CAN_PED_PICK_UP_ITEM

```c
// 0x886750AC410F0141
BOOL _CAN_PED_PICK_UP_ITEM(Ped p0, Any item);
```

## Parameters
* **p0**:
* **item**:

## Return value

## Research
```json
{
 "rva": "0x04BC7340",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "64-bit item key -> carriable definition in DAT_14ab7f988 (140a35100), then the 144beef50 can-carry test; scripts pass inventory item keys such as 0xCC8B2EC5037E818D for the player | blind second reading: _CAN_PED_PICK_UP_CARRIABLE"
}
```
