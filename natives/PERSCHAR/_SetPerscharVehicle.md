---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_PERSCHAR_VEHICLE

```c
// 0xF390851D9963DA7B
void _SET_PERSCHAR_VEHICLE(Entity p0, Vehicle p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB0A0",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(perschar,vehicle): handler resolves the vehicle (FUN_140d35050, CVehicle) and FUN_144bdf9c0 hands it to the perschar runtime object (FUN_140445600 +0x40) via FUN_1416fdd70; 6 calls in storyhubs; sorts after _SET_PERSCHAR_VEHICLE_MODEL (X_SUFFIX before X) and before _SET_PLAYER_FACIAL_MOOD"
}
```
