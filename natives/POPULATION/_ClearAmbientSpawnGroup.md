---
ns: POPULATION
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_AMBIENT_SPAWN_GROUP

```c
// 0x8C2CE1A84EECE381
void _CLEAR_AMBIENT_SPAWN_GROUP(int group);
```

## Parameters
* **group**:

## Research
```json
{
 "rva": "0x044FD960",
 "calls": 220,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(group): DAT_14a951d08[group] -> resets every item (FUN_1430f70c0, as _CLEAR_ALL_AMBIENT_SPAWN_GROUPS does for all); scripts call it on 0xE8A7's group after 0xC049(group, 0)",
 "estimate": "POPULATION::_CLEAR_AMBIENT_SPAWN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group): DAT_14a951d08[group] -> FUN_1430f70c0 resets every item; follows 0xC049EED3DA515380(group, 0); X_ITEM < X order with D4FA holds, but the same order conflict as D4FA applies"
}
```
