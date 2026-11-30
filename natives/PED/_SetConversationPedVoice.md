---
ns: PED
confidence: rage.tools estimate low
---
## _SET_CONVERSATION_PED_VOICE

```c
// 0x969EC4B3DBF5952A
void _SET_CONVERSATION_PED_VOICE(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6AB0",
 "calls": 34,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_CONVERSATION_PED_VOICE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves ped, gets its component slot 0x40 (FUN_144ef6280) and writes the hash to +0x138; scripts set it next to SET_AMBIENT_VOICE_NAME and other per-ped audio setters; voice noun is a guess."
}
```
