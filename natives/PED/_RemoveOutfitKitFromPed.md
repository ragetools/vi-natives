---
ns: PED
aliases: ["_REMOVE_PED_OUTFIT_ITEM"]
confidence: rage.tools exe-ghidra-consensus
---
## _REMOVE_OUTFIT_KIT_FROM_PED

```c
// 0xD91AA37E72B91618
void _REMOVE_OUTFIT_KIT_FROM_PED(Ped p0, Hash kit);
```

## Parameters
* **p0**:
* **kit**:

## Research
```json
{
 "rva": "0x03E8F1D0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "resolves the ped, checks the kit against its model's kit sets (DoesKitExist / second set) and removes it from the ped's appearance component (1427a9bc0/1427a9d10 then 142798b60); scripts loop over IncludedKit entries | blind second reading: _REMOVE_PED_KIT"
}
```
