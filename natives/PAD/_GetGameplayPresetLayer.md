---
ns: PAD
confidence: rage.tools estimate low
---
## _GET_GAMEPLAY_PRESET_LAYER

```c
// 0xBB1B5FAE4489DB07
int _GET_GAMEPLAY_PRESET_LAYER(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCADB0",
 "calls": 107,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PAD::_GET_GAMEPLAY_PRESET_LAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> FUN_1441caa40 returns the 2-byte (id,slot) handle of a hash in registry DAT_14ab77b90 (\"minigame\", \"GameMode\", \"CUTSCENE\"); result is the layer argument of 0x57C0/0xFCF5; renamed from _GET_GROUP_FROM_HASH, which sorts after the shipped _GET_GROUP_FORMATION (0x4bcae10) that follows this handler; GET_GA.. fits (GET_FIRST_ENTITY_PED_IS_CARRYING, GET_GROUP_FORMATION); words g"
}
```
