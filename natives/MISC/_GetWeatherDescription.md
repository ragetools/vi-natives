---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_WEATHER_DESCRIPTION

```c
// 0x12BE9A65F39CEAC2
Any _GET_WEATHER_DESCRIPTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88700",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_WEATHER_DESCRIPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weatherTypeHash) -> 64-bit label: 143eaf290 141cd5210(hash) index into weather table DAT_14ab45eb8 (0x38 stride), UI record +0x30 -> +0x18 (64-bit text hash); gamemodes UI binding stores it next to the day/night label; field meaning guessed"
}
```
