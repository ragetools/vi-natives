---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _SET_PROTAGONIST_RELATIONSHIP_LEVEL

```c
// 0xE511D254B392363D
void _SET_PROTAGONIST_RELATIONSHIP_LEVEL(int level, Hash reason);
```

## Parameters
* **level**:
* **reason**:

## Research
```json
{
 "rva": "0x04508950",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "player manager +0x17c = value clamped to [+0x18c lower, +0x188 upper] bounds and 100, posts a relationship event with the hash; scripts pass _GET_RELATIONSHIP_STAT_INT values; sorts after its _LOWER/_UPPER_BOUND setters as a prefix",
 "estimate": "PLAYER::_SET_PROTAGONIST_RELATIONSHIP_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, hash) -> thunk_FUN_142851bd0: player manager DAT_14a94b7a8 +0x17c = value clamped to [+0x18c, +0x188] and to 100, clears +0x180, then posts an event (FUN_14270b980) with the hash (default 0xC401B1A5) to DAT_14ab7f658; values come from 0x3BD829C2732F126A(tier hash), a lookup in the +0x140 map that _APPLY_RELATIONSHIP_CHANGE also reads, followed by per-character calls for jason"
}
```
