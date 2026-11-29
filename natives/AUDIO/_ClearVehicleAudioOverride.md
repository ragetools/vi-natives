---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CLEAR_VEHICLE_AUDIO_OVERRIDE

```c
// 0x114F718A70422197
void _CLEAR_VEHICLE_AUDIO_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2AA0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_CLEAR_VEHICLE_AUDIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle): CVehicle resolver, FUN_144c0e1e0 checks FUN_1414a1c90, takes vehicle component FUN_1400f7490 and when FUN_1411f9eb0(comp+0x40,1,1,1,0) is 0 calls FUN_140d7c090(FUN_14205f070(type,id), 0); called on a tagged vehicle after _CLEAR_ALL_SEAT_PREFERENCE_SLOTS and before _CLEAR_VEHICLE_TASKS; bracket _CLEAR_DIALOGUE_HISTORY < x < 0xBB80 < FREEZE_MICROPHONE"
}
```
