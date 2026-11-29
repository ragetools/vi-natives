---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_RADIO_OVERRIDE

```c
// 0xA39D75E25DCB8010
BOOL _REMOVE_ENTITY_RADIO_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF7DB0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_REMOVE_ENTITY_RADIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: owner 8 (1419770a0) then, for the entity's emitter (141977810 ? 1424704f0 : 14183b4c0 -> 14245c430), clears one settings field that 144c05810 writes; called after 4ED9 when a mission releases a vehicle; which field is unknown"
}
```
