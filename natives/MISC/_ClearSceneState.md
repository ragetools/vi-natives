---
ns: MISC
aliases: ["CLEAR_SCENARIO_SPAWN_HISTORY"]
confidence: rage.tools estimate low
---
## _CLEAR_SCENE_STATE

```c
// 0x06F0F25CE8AA699A
void _CLEAR_SCENE_STATE();
```

## Research
```json
{
 "rva": "0x03E832D0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_SCENE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): thunk 0x142b0e430 (decompile halts); one call in gamemodes cleanup next to 0xCB698BE5499AABE9(0); bracket after CLEAR_ROOM_FOR_ENTITY; placeholder",
 "scripthook_vi_guess": "CLEAR_SCENARIO_SPAWN_HISTORY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
