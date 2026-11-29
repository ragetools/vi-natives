---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_INTERACTION_PROGRESS

```c
// 0x45D685814FA02FEC
void _SET_INTERACTION_PROGRESS(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045079B0",
 "calls": 109,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, float) FUN_144511120 writes +0x930 of the class-0xD5CBB7E8 object only while its state +0x1E0 is in one of two states; scripts feed accumulators of GET_FRAME_TIME/GET_CONTROL_NORMAL toward 1.0; noun aligned with the shipped INTERACTION family"
}
```
