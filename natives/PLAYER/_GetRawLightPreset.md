---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_RAW_LIGHT_PRESET

```c
// 0x4433B5071F5FDAB2
BOOL _GET_RAW_LIGHT_PRESET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501640",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RAW_LIGHT_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light) -> u8: FUN_144516a70 = byte +0x44 of the light record; gamemodes passes the result to the preset getters 0xF4B2/0x97A1/0xE3CE and shows it in UI slot 39; it must sort after GET_RANDOM_MODEL_FROM_POPULATION_SET, so the word before LIGHT is a guess"
}
```
