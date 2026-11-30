---
ns: PED
aliases: ["_REQUEST_PED_DETACH_PROPS_AT_SLOTS"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_ATTACH_SLOT_PROPS_VISIBILITY

```c
// 0xD3DC4A2C27EBE4E7
void _REQUEST_PED_ATTACH_SLOT_PROPS_VISIBILITY(Ped p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C11A30",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_ATTACH_SLOT_PROPS_VISIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Same body as 0x4C1B but on the objects in the attach slots named by the hash array (140545750 slot lookup); scripts pass {human_left_hand, human_right_hand} or {human_rucksack_back, human_duffle_back} with 0; undone by 0xFF89."
}
```
