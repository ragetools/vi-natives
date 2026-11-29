---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_RECOGNITION_OF_KIT_BY_LAW

```c
// 0xC89881405AB31556
float _GET_RECOGNITION_OF_KIT_BY_LAW(Entity p0, int p1, int p2, BOOL p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E87550",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "LAW::_GET_RECOGNITION_OF_KIT_BY_LAW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, kitHash, lawFaction or 0 for the default at +0xcc00, bool IS_LAW_INCIDENT_ACTIVE, unused, bool, bool) -> float: core 143eb0070 takes ped law component FUN_14053c150, checks the kit in table DAT_14ab566c0 (via model +0x60), then 142dc4720 returns the max of a 0..1 value over up to three law knowledge records (faction slot 140081740, owner, ECS +0x9c); shared func_3DBFAA expand"
}
```
