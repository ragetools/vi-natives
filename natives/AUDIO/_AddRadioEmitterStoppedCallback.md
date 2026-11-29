---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_RADIO_EMITTER_STOPPED_CALLBACK

```c
// 0x11D6D35159CBF789
int _ADD_RADIO_EMITTER_STOPPED_CALLBACK(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF0BB0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_RADIO_EMITTER_STOPPED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity,Delegate)->int: the delegate is checked in the script heap and FUN_144c10510 -> FUN_141c2efb0(.., type 4, ..) registers it on the entity's radio emitter (radio manager DAT_14ab5cdf8, FUN_141977810), returning a handle; 0x162F (type 3) and 0x0EBE (type 2) are its siblings, all three set together on one prop; bracket ADD_PED_TO_CONVERSATION < x < 0x162F; the event word is a g"
}
```
