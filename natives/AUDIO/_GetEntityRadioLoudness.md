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
 "estimate_evidence": "confidence:low: (entity) -> float: emitter path FUN_142470850 or vehicle audio float +0x39C; script buckets it 0..1 into three levels (0.25/0.75/1.0) and waits for it to settle within 0.1; volume-like, but VOLUME sorts above STATION, so the word is chosen to fit"
}
```
