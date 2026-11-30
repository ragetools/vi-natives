---
ns: SCRIPT
aliases: ["_TAG_CLEANUP_SCOPE_MODE_EIGHT"]
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_CLEANUP_SCOPE_OBJECTS

```c
// 0x77ED75D81388E968
void _TAG_CLEANUP_SCOPE_OBJECTS(Hash scope);
```

## Parameters
* **scope**:

## Research
```json
{
 "rva": "0x04465FE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "144478af0 -> 142a1be40: 142a19690(mgr, scope, flags {0,0,0,0,0,0,8}), the scope cleanup job with mode bit 8 only (0x83B0 uses 1, 0xD5CD 2); what bit 8 covers is unread, noun is a guess. Called with 'phonecall' after many dismissals. | blind second reading: _TAG_CLEANUP_SCOPE_OBJECTS_BY_TAG"
}
```
