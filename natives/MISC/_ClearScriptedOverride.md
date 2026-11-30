---
ns: MISC
aliases: ["CLEAR_SCENARIO_SPAWN_HISTORY", "_CLEAR_SCENE_STATE"]
confidence: rage.tools estimate low
---
## _CLEAR_SCRIPTED_OVERRIDE

```c
// 0x06F0F25CE8AA699A
void _CLEAR_SCRIPTED_OVERRIDE();
```

## Research
```json
{
 "rva": "0x03E832D0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_SCRIPTED_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "() if pending flag 0x1498f8054 is set, clears it and stores the queued value into a locked global record; one gamemodes cleanup call; official GTA V void() name in order after CLEAR_ROOM_FOR_ENTITY, also modpapi's inferred name",
 "scripthook_vi_guess": "CLEAR_SCENARIO_SPAWN_HISTORY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
