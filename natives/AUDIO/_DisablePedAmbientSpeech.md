---
ns: AUDIO
aliases: ["_DISABLE_PED_AMBIENT_REACTIONS"]
confidence: rage.tools estimate low
---
## _DISABLE_PED_AMBIENT_SPEECH

```c
// 0x4B82B05DFBDE3A99
void _DISABLE_PED_AMBIENT_SPEECH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FE320",
 "calls": 1702,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_DISABLE_PED_AMBIENT_SPEECH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1420f4f40(entity, flags): ped speech component (slot 0x40, holds the conversation voice) gets flag bit0 into +0x2C/+0x4C bits and bit1 into +0x38; scripts pass 1 right after STOP_PED_SPEAKING and 0 before releasing the ped"
}
```
