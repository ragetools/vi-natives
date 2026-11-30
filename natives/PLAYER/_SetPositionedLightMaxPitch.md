---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_POSITIONED_LIGHT_MAX_PITCH

```c
// 0x68AB1A770D784686
void _SET_POSITIONED_LIGHT_MAX_PITCH(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508720",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_POSITIONED_LIGHT_MAX_PITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "same 0x90-byte light record +0x68 = radians*57.2958 (degrees), dirty +0x81; gamemodes sets it with 0xBC6D from one slider (pi/2 in mode 3); which axis is a guess"
}
```
