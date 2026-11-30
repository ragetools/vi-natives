---
ns: PED
aliases: ["_SET_AVOIDANCE_FLAGS_ON_ENTITY"]
confidence: rage.tools estimate low
---
## _SET_ALL_PED_BEHAVIOUR_FLAGS

```c
// 0x112DDA7969E67998
void _SET_ALL_PED_BEHAVIOUR_FLAGS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12310",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ALL_PED_BEHAVIOUR_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, flags): reads a 23-bit flag word (14003d080) and writes flags & 0x7FFFFF via 141fefa80 when different; scripts pass 64, 16384, 16448 on peds being set up (relationship, loadout, blocking events). Noun guessed."
}
```
