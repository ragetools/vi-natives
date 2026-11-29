---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_PED_TIMED_LAW_EXEMPTION

```c
// 0x2353393EF86BDFC2
void _SET_PED_TIMED_LAW_EXEMPTION(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C1B460",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_SET_PED_TIMED_LAW_EXEMPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash, seconds): 143c1b680 same chain as 0xA3DD, 14301c240 adds (hash, seconds x const) to the ped component list +0x55a0; script calls (PLAYER_PED_ID, 0, 0); pair with 0xA3DD, longer name sorts first as the handlers do"
}
```
