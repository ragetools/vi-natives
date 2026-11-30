---
ns: LAW
aliases: ["_ARE_ANY_RECENT_PLAYER_TARGETS_DOWN"]
confidence: rage.tools estimate low
---
## _ARE_ANY_WITNESSES_TO_PLAYER

```c
// 0xCE3B788D5B3C6F40
BOOL _ARE_ANY_WITNESSES_TO_PLAYER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FC8B0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_ARE_ANY_WITNESSES_TO_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "(player) -> bool: local player ped component +0x10E0 entity-ref list (+0x20, count +0x28); true when an entry resolves, FUN_1452b2cb0 says dead/incapacitated and its float +0x48 > 0; scripts AND it with no wanted incident. Noun guessed"
}
```
