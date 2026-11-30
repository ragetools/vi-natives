---
ns: LAW
confidence: rage.tools estimate low
---
## _SUPPRESS_LAW_REACTIONS_TO_PED

```c
// 0x7B8DBF7F6AEE79ED
void _SUPPRESS_LAW_REACTIONS_TO_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E927D0",
 "calls": 69,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SUPPRESS_LAW_REACTIONS_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped, gets its law component (shared with CLEAR_CRIME_RECORD_FOR_PED path) and sets/clears bit 22 of +0x10; scripts toggle it with STOP_PED_SPEAKING, DISABLE_PED_PAIN_AUDIO and 0x6966 on scripted peds."
}
```
