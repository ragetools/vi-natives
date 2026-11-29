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
 "estimate_evidence": "confidence:low: (index, float rad) -> FUN_14450fe70: same 0x90-byte record +0x68 = value*57.2958 (degrees), +0x81 = 1; gamemodes sets it and 0xBC6D to one slider value (pi/2 in mode 3), getter 0xEF7E0783BE5A240B returns it; offsets +0x68 < +0x6c < +0x70 < +0x74 follow the handler order 68AB < BC6D < 83F2 < DCB6; axis words guessed"
}
```
