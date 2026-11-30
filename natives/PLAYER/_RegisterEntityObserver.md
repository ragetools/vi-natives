---
ns: PLAYER
aliases: ["REFRESH_PLAYER_STATE"]
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_OBSERVER

```c
// 0xCE0D593AE3BF0383
void _REGISTER_ENTITY_OBSERVER(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04504B30",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_REGISTER_ENTITY_OBSERVER",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: the handler only takes and releases the script lock. story000 calls it when an item key is first added to a counter map (Method_18(item,1)); name is a guess from that use."
}
```
