---
ns: PED
aliases: ["_DOES_PED_HAVE_ACTIVE_MOTION_FLAGS"]
confidence: rage.tools estimate low
---
## _DOES_PED_HAVE_COMBAT_STANCE

```c
// 0xE986E78B94B9F40F
BOOL _DOES_PED_HAVE_COMBAT_STANCE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF37D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_DOES_PED_HAVE_COMBAT_STANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Tests a motion-flag bit (mask set 2, bit 1) in the ped's move component +0x1EB0->+0x20; script saves it with combat attributes 28 and 61 and later restores it through 0xD7E6."
}
```
