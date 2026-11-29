---
ns: PED
confidence: rage.tools estimate low
---
## _SET_RESPONDS_TO_EVENTS

```c
// 0x0309AB028BDB9FDC
void _SET_RESPONDS_TO_EVENTS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB560",
 "calls": 79,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_RESPONDS_TO_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_144bdf5c0 gets ped component 0x3a (FUN_141680e70), creating it (FUN_145a85e70) only when setting true, and writes the bool to +0x220; set among groups of SET_PED_CONFIG_FLAG on companion/staged peds and on hidden no-collision peds; meaning unknown (name is the earlier model guess); bracket SET_RELATIONSHIP_GROUP_AFFECTS_WANTED_LEVEL < x < SET_SCENARIO_PED_DENSITY_M"
}
```
