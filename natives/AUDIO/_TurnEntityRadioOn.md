---
ns: AUDIO
aliases: ["_TUNE_ENTITY_RADIO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TURN_ENTITY_RADIO_ON

```c
// 0x31B01D2DA84EFE7B
BOOL _TURN_ENTITY_RADIO_ON(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04BFA5C0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, bool) -> bool: kind-1 counterpart of E762, through the emitter path 14245c5b0 that 5F75 uses; scripts call it on the vehicle once its engine is running, next to a music event | third blind reading agrees: _TURN_ENTITY_RADIO_ON"
}
```
