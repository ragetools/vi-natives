---
ns: SCRIPT
aliases: ["_ADD_OWNED_ENTITIES_IN_VOLUME"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ADD_OWNED_ENTITY_VOLUME_RESOURCE

```c
// 0x3E0305B7E716C140
int _ADD_OWNED_ENTITY_VOLUME_RESOURCE(int volume, BOOL p1, BOOL p2);
```

## Parameters
* **volume**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C04B50",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Volume counterpart of 0xF919: builds script command type 0x35 (volume, two bools), submits it to the script handler, returns an int id. Script passes _TAG_GET_VOLUME(..), 1, 1. | adjudicated (A)"
}
```
