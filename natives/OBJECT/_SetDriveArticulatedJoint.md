---
ns: OBJECT
aliases: ["SET_DRIVE_ARTICULATED_JOINT"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_DRIVE_ARTICULATED_JOINT

```c
// 0x40BAB5B3BF4A5426
void _SET_DRIVE_ARTICULATED_JOINT(Entity p0, BOOL toggle, int joint, float target, float speed);
```

## Parameters
* **p0**:
* **toggle**:
* **joint**:
* **target**:
* **speed**:

## Research
```json
{
 "rva": "0x04506760",
 "calls": 153,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "GTA V SET_DRIVE_ARTICULATED_JOINT(object,toggle,joint) matches first three args; handler resolves dynamic entity, checks joint, toggles drive in a per-joint hash map; scripts call it after setting angle/speed strengths (0x2DE7/0xF5D6) with toggle 1/0; 153 calls",
 "estimate": "OBJECT::SET_DRIVE_ARTICULATED_JOINT",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: GTA V OBJECT::SET_DRIVE_ARTICULATED_JOINT(Object, BOOL toggle, int joint) has the same first three arguments in the same order; GTA VI adds two floats (target, speed: scripts pass the ratio just given to 0xD83F and 0.05). Handler: CDynamicEntity (types 2-4), FUN_14450d4a0 joint check, component FUN_1450bb780: true stores (target, speed) for the joint (FUN_143be5290), false removes "
}
```
