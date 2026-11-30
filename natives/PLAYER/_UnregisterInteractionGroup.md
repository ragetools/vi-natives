---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _UNREGISTER_INTERACTION_GROUP

```c
// 0xD00BBC05BA38C563
void _UNREGISTER_INTERACTION_GROUP(int group);
```

## Parameters
* **group**:

## Research
```json
{
 "rva": "0x0450A780",
 "calls": 4596,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_141761000 queues a deferred delete (FUN_1402e5b80(4)) of the handle; all 4596 calls are guarded by PLAYER._IS_INTERACTION_GROUP_VALID(h) and followed by zeroing the handle.",
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_GROUP",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: after UNREGISTER_INTERACTIVE_FOCUS; deferred FUN_140bd3130(0x4F,h) deletes the class-0x6FB75677 group that shipped _REGISTER_INTERACTION_GROUP (0x4C941FA2) creates; every call is guarded by shipped _IS_INTERACTION_GROUP_VALID(h); first of an unregister run (0x450a780..0x450a950) that mirrors the register run 0x4504dd0..0x45050e0 one for one; conflicts in order with _UNREGISTER_INTERAC"
}
```
