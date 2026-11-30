---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_PED_TIMED_LAW_EXEMPTION

```c
// 0x2353393EF86BDFC2
void _SET_PED_TIMED_LAW_EXEMPTION(Ped p0, int p1, float p2);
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
 "estimate_evidence": "143c1b680: same chain as 0xA3DD but 14301c240 adds (hash, value*3600) to the ped component list +0x55a0 and stamps the time; switchscenes calls (PLAYER_PED_ID, 0, 0)."
}
```
