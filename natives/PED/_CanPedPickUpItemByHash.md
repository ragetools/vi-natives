---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _CAN_PED_PICK_UP_ITEM_BY_HASH

```c
// 0x249E9AA3C3874C8E
BOOL _CAN_PED_PICK_UP_ITEM_BY_HASH(Ped p0, Hash item);
```

## Parameters
* **p0**:
* **item**:

## Return value

## Research
```json
{
 "rva": "0x04BC72E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "hash -> carriable definition index in DAT_14ab7f988 (143048370), then the same 141b472d0(ped, 0, def) and flag 0x18 test as 0x8867; one gamemodes call for the player | blind second reading: _CAN_PED_PICK_UP_CARRIABLE_BY_HASH"
}
```
