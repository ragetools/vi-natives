---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_INTERACTION_END_CALLBACK

```c
// 0x40CFD84F380A3AC0
void _REGISTER_INTERACTION_END_CALLBACK(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504D00",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(interaction, delegate) -> void: FUN_1445146e0 resolves CPlayerAction (0xD5CBB7E8) and FUN_1436cf6c0 appends the delegate to list +0x908 (cap 16) through FUN_145993a50, the helper 0x738C uses; scripts register it next to _REGISTER_INTERACTION_ON_TRIGGERED on the same action and its callback undoes what the trigger callback set up (0xEB6E removes the hashes 0xA2BD added; another deletes a group); b"
}
```
