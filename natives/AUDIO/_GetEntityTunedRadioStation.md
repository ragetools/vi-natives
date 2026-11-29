---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_ENTITY_TUNED_RADIO_STATION

```c
// 0x54A9D57ABE784094
int _GET_ENTITY_TUNED_RADIO_STATION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4140",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_ENTITY_TUNED_RADIO_STATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> hash: vehicle audio (non-emitter) dword +0x380, 0 otherwise; script uses it as the fallback station when _GET_ENTITY_RADIO_STATION is 0/0x48548C26 or 2D6C is false; must sort after GET_ENTITY_RADIO_STATION"
}
```
