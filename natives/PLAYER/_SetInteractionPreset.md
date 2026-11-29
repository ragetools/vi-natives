---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_INTERACTION_PRESET

```c
// 0x6377BDA09140EF83
void _SET_INTERACTION_PRESET(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507870",
 "calls": 3600,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, hash) FUN_144511250 resolves class 0xD5CBB7E8 (FUN_1409e4c30) and queues command vtable 0x146625A20 with the hash; applied to the children 0xE6BEECFBD2FD1986 fetches from a _REGISTER_INTERACTION_GROUP group, beside 0x48226A6B and _REGISTER_INTERACTION_ON_TRIGGERED; hashes 0x4F418EFB/0x5BFB936A/0x914B67CF unresolved in the text table; field meaning a guess"
}
```
