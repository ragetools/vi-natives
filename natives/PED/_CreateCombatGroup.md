---
ns: PED
confidence: rage.tools estimate low
---
## _CREATE_COMBAT_GROUP

```c
// 0xAAAFF85ECD474B49
void _CREATE_COMBAT_GROUP(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCFF70",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_CREATE_COMBAT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&script struct): FUN_143ce9810 copies the struct (name hash f_10, floats 6.0/50.0, ints 10/95/4, hash array f_50) into a 200-byte engine definition (FUN_1419481b0 init, FUN_142e89200 copy) and registers it with FUN_1419483a0 in the hash map 0x149e40c58 that 0x8CC3E571D2F493D1 assigns peds to and 0x879D clears them from; scripts then call 0x9649072BAF011119(name hash, PLAYER_PED_ID"
}
```
