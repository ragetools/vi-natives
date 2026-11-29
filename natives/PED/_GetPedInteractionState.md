---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_INTERACTION_STATE

```c
// 0x1DC671CA5DD91A31
unsigned int _GET_PED_INTERACTION_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C18280",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_INTERACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped (CPed) + int -> 14093e180(&out, ped, int) returns a u32; callers pass 4 mostly; nothing in the handler names the state"
}
```
