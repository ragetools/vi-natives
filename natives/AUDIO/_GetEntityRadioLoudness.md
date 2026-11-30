---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_ENTITY_RADIO_LOUDNESS

```c
// 0x93D7D93C96518E53
float _GET_ENTITY_RADIO_LOUDNESS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4060",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_ENTITY_RADIO_LOUDNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity radio audio object float +0x39C, or emitter path 142470850; script buckets it 0..1 into three levels and waits for it to settle; sorts between _GET_ENTITY_RADIO_GENRE and _GET_ENTITY_RADIO_STATION"
}
```
