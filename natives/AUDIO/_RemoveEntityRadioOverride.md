---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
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
 "evidence": "(entity) -> bool: resolves the entity audio emitter (owner 8) and clears a settings field via 1424704f0/14245c430, the field 9C96 writes; called with 4ED9 on a vehicle before SKIP_RADIO_STATION_FORWARD | blind second reading: _REMOVE_ENTITY_RADIO_EMITTER"
}
```
