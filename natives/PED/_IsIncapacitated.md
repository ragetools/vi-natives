---
ns: PED
confidence: rage.tools estimate low
---
## _IS_INCAPACITATED

```c
// 0x8DB981B67C2A6B29
BOOL _IS_INCAPACITATED(Ped p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCF870",
 "calls": 72,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_INCAPACITATED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, bool, bool) -> task tree +0x350 holds task 0x13f and, per the bools, not sub-tasks 0x132/0x12f, and not 0x12c; scripts OR it with IS_PED_RAGDOLL and 0xDD4463DDB0170BA1 before reacting; noun guessed"
}
```
