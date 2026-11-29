---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_CAN_PLAYER_START_INTERACTIONS

```c
// 0xA9E47CBABF8E33DD
void _SET_CAN_PLAYER_START_INTERACTIONS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506300",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_CAN_PLAYER_START_INTERACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): FUN_144512960 writes DAT_146D318A4 (beside DAT_146d3189c that _OVERRIDE_INTERACTION_MODE drives); FUN_142846870 proceeds only when it is 1; always set opposite to 0xE517 by the same scripts; meaning guessed; after 0xE517, before SET_DATA_RECORD_ENABLED"
}
```
