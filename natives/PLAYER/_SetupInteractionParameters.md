---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SETUP_INTERACTION_PARAMETERS

```c
// 0xF48DDC9DEA4ABEAA
void _SETUP_INTERACTION_PARAMETERS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045090B0",
 "calls": 51,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SETUP_INTERACTION_PARAMETERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, struct*) -> FUN_14450f860 -> FUN_1436d0780: class 0xD5CBB7E8 object; copies a 0x18-byte struct (float f_0 1.0/1.2/2.0/3.0, int f_4, string at +0x10) into +0x200..+0x218 and sets +0x228; applied to ids from _REGISTER_STANDALONE_INTERACTION and _ADD_INTERACTION_OPTION; sorts SET_WANTED_LEVEL_DIFFICULTY < it < SIMULATE_PLAYER_INPUT_GAIT, so only SETUP_/SH*/SI* verbs fit"
}
```
