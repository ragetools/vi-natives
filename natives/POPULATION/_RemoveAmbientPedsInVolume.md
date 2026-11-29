---
ns: POPULATION
confidence: rage.tools estimate low
---
## _REMOVE_AMBIENT_PEDS_IN_VOLUME

```c
// 0x9CDD08BFDE9ED873
void _REMOVE_AMBIENT_PEDS_IN_VOLUME(unsigned int p0, int p1, int p2, int p3, int p4, int p5);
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
 "rva": "0x04505590",
 "calls": 12,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "POPULATION::_REMOVE_AMBIENT_PEDS_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mask, mask, model/type, int, int, volume): FUN_144513280 walks ped pool DAT_14abb6918, keeps non-player peds inside volume FUN_1415a98f0(param 6) (vfunc +0xB0 point test, the lookup _REMOVE_AMBIENT_AVOIDANCE_RESTRICTION uses) that match the filter built from the masks (&0x1FFFFFFF), and removes them (FUN_140f96b70, FUN_14124d700); scripts pass (0x20000,0,0,0,0,0) or a volume; betw"
}
```
