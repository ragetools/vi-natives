---
ns: PED
confidence: rage.tools estimate low
---
## _CALM_PED_TOWARDS_ALL_PEDS

```c
// 0x00D2F92BE706DCA6
void _CALM_PED_TOWARDS_ALL_PEDS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7040",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CALM_PED_TOWARDS_ALL_PEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144bef300: component 1407ba8d0 -> 1439a1120 resets all slots of the 8-handle list +0x6a4 (count +0x6c4) to 0x1FFFF; 0xCB36 adds one ped to that list and 0x8453 (estimated _CALM_PED_TOWARDS_PED) removes one; sorts between them"
}
```
