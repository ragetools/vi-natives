---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_RUNNING_BEHAVIOUR_OF_TYPE

```c
// 0x5342057DE5A227FD
BOOL _IS_PED_RUNNING_BEHAVIOUR_OF_TYPE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD17B0",
 "calls": 765,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_RUNNING_BEHAVIOUR_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_144be7120: component FUN_144f013e0 (the one holding the 128-bit suppressed event-type mask +0x5ac) bit +0x5a1&1, then the current item (FUN_144f01450, +0x110/+0x118) definition at +0xfa4/+0xfa8 has first u32 == hash arg; literal hashes (0x0E37C6DE, 0x1855C6F5...) unresolved by text table and joaat of reaction words; sorts before its twin by the underscore rule; noun guessed"
}
```
