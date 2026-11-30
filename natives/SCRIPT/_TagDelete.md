---
ns: SCRIPT
aliases: ["_TAG_DISMISS"]
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_DELETE

```c
// 0xC181F49F6446A4A6
void _TAG_DELETE(Hash tag);
```

## Parameters
* **tag**:

## Research
```json
{
 "rva": "0x044662C0",
 "calls": 2778,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "145a69620 -> 141cfc8e0 -> 142999c70(mgr, id, 0..): per record type (ped, perschar, train, volume, scenario point, pickup) removes the runtime objects. Scripts call it when a tagged ped is not visible and on mission cleanup; distinct from _TAG_RELEASE. | blind second reading: _TAG_DELETE"
}
```
