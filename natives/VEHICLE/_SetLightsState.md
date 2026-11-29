---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LIGHTS_STATE

```c
// 0x322DBCF7D628E999
void _SET_LIGHTS_STATE(Entity p0, int p1, BOOL p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A90310",
 "calls": 132,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LIGHTS_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int, bool, int, int) FUN_144aa1570 on component FUN_144e9dbe0: the bool picks FUN_1419b8e40 (with p3) or FUN_14006d920 (with the current value of p1); the next handler 0xE4DD7ADC passes the same cells to FUN_144aa1500; nothing ties it to lights"
}
```
