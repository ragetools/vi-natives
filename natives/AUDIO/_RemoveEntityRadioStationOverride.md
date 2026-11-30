---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_RADIO_STATION_OVERRIDE

```c
// 0x4ED9D3B85094E07B
BOOL _REMOVE_ENTITY_RADIO_STATION_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF7E10",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_REMOVE_ENTITY_RADIO_STATION_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity) -> bool: same shape as A39D but clears through 1424703d0 (shared with REMOVE_PORTAL_SETTINGS_OVERRIDE); called on a vehicle right before A39D; field identity guessed"
}
```
