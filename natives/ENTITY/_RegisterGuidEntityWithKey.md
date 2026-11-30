---
ns: ENTITY
aliases: ["_REQUEST_GUID_ASSET"]
confidence: rage.tools estimate low
---
## _REGISTER_GUID_ENTITY_WITH_KEY

```c
// 0x87B39BF60F47B847
Any _REGISTER_GUID_ENTITY_WITH_KEY(Any* p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044606B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_REGISTER_GUID_ENTITY_WITH_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Turns the 16-byte Guid ref into an id (145335670), mixes it with the 64-bit key into a request key, inserts it in request table 147bd7930 and returns the key; shared.cs uses it in place of 0x739C when flag 0x08000000"
}
```
