---
ns: LAW
confidence: rage.tools estimate low
---
## _ABSOLVE_PED_WITNESS_RECORDS

```c
// 0x765EEACC6CBCDD50
void _ABSOLVE_PED_WITNESS_RECORDS(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C041B0",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "LAW::_ABSOLVE_PED_WITNESS_RECORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, jurisdiction hash, other ped or null): 143c395b0 -> 142af5650 walks the law record map (lock DAT_1492c73e8) for the hash and calls 145ab5180 on matching records (null = all); scripts call it after 0x0E31(player,\"law\") and before 0xA5A3; bracket _ABSOLVE_PED_FROM_WITNESSES..ACTIVATE_GOAL_CONTEXT"
}
```
