---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_SPEECH_FOR_PED

```c
// 0x8E9AFE80626AEE27
BOOL _ADD_VEHICLE_SPEECH_FOR_PED(Entity p0, unsigned int p1, Entity p2, int p3, int p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x04BF10B0",
 "calls": 26,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_VEHICLE_SPEECH_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash, vehicle, int, int, int) -> bool: CPed and CVehicle resolvers, ped component FUN_14074f4f0 (added as id 10 by FUN_14052a0c0 when missing), FUN_1437e13a0 tests the hash and FUN_1437e11d0(comp, hash, vehicle, p5, p4+1, p6) adds it, true when added; called on the player with _TAG_GET_VEHICLE; must sort after 0xFDA0 and before _AUDIO_ASSET_CREATE"
}
```
