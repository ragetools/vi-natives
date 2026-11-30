---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _ADD_INTERACTION_OPTION

```c
// 0xA484B343073ABC02
int _ADD_INTERACTION_OPTION(int group, Hash verb);
```

## Parameters
* **group**:
* **verb**:

## Return value

## Research
```json
{
 "rva": "0x044FBFC0",
 "calls": 1775,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_140c87100 creates a class 0xD5CBB7E8 child under the interaction group with the verb hash and returns its id; scripts take the id to 0x48226A6B flags and _REGISTER_INTERACTION_ON_TRIGGERED.",
 "estimate": "PLAYER::_ADD_INTERACTION_OPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, verb hash) -> child id: FUN_140c87100 creates a class 0xD5CBB7E8 child under the group (verb hash at +0x448: taunt, accept, give, help) and returns +0x248; scripts pass it to 0x4822 and 0x6377BDA09140EF83; last of the ADD_INTERACTION run, before ADD_PROP_SET_FOR_VEHICLE; noun unconfirmed"
}
```
