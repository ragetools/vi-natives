---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRIGGER_ROBBERY_SITE_PED_REACTION

```c
// 0x8540D7475BA32A23
void _TRIGGER_ROBBERY_SITE_PED_REACTION(unsigned int p0, Entity p1, Entity p2, unsigned int p3, float p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x0446A870",
 "calls": 20,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "SCRIPT::_TRIGGER_ROBBERY_SITE_PED_REACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446a950 -> 142dfde30: the site's ped entry (1406e5ea0) and ped component slot 0x39 (the one 102C resets) with (other ped, mode hash, float -1.0, bool); mode hashes 0x4AB6D257, 0x104737C4"
}
```
