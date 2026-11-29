---
ns: PED
confidence: rage.tools estimate low
---
## _SET_CONVERSATION_PED_VOICE

```c
// 0x969EC4B3DBF5952A
void _SET_CONVERSATION_PED_VOICE(Entity p0, unsigned int p1);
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
 "estimate_evidence": "confidence:low: CPed -> component slot 0x40 (FUN_144ef6280) +0x138 = hash; scripts pick the hash by IS_PED_MALE beside other per-sex setters (0xB565, 0x86D4); voice is a guess; must sort after SET_COMBAT_FLOAT and before 0x0B0E"
}
```
