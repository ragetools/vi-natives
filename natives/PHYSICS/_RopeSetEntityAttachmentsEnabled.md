---
ns: PHYSICS
aliases: ["_ROPE_SET_FROZEN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ROPE_SET_ENTITY_ATTACHMENTS_ENABLED

```c
// 0xB333AB9E28861EC7
void _ROPE_SET_ENTITY_ATTACHMENTS_ENABLED(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04461B40",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets/clears bit 0 of a flag byte on the entity's attachment object and, on change, resets per-attachment state arrays; script calls it with 0 after an anim scene removes entities. | third blind reading agrees: _ROPE_SET_ATTACHMENTS_ENABLED"
}
```
