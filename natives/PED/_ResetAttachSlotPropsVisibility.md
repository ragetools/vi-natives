---
ns: PED
aliases: ["_RESET_ATTACHED_PROPS_AT_SLOTS"]
confidence: rage.tools estimate low
---
## _RESET_ATTACH_SLOT_PROPS_VISIBILITY

```c
// 0xFF89AC1327885E72
void _RESET_ATTACH_SLOT_PROPS_VISIBILITY(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C11C30",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_RESET_ATTACH_SLOT_PROPS_VISIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, hash array): the reset of 0xD3DC limited to the listed attach slots: clears task flag bit 0x40 if the task item is listed, 141d0b690(comp, 2) on each slot object; scripts pass the same hand/back slot arrays."
}
```
