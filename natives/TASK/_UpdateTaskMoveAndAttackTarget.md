---
ns: TASK
confidence: rage.tools estimate low
---
## _UPDATE_TASK_MOVE_AND_ATTACK_TARGET

```c
// 0xC554E190C71CC675
void _UPDATE_TASK_MOVE_AND_ATTACK_TARGET(Entity p0, Any p1, Any p2, Any p3, Any p4, int p5, Any p6, Any p7, Any p8, Any p9, Any p10, Any p11, Any p12, Any p13, Any p14, Any p15, Any p16, BOOL p17);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:
* **p14**:
* **p15**:
* **p16**:
* **p17**:

## Research
```json
{
 "rva": "0x044CBE70",
 "calls": 32,
 "arg_cells": 19,
 "return_cells": 0,
 "estimate": "TASK::_UPDATE_TASK_MOVE_AND_ATTACK_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, 16-cell target struct, bool): FUN_1444d1da0 finds ped task type 0xDE (FUN_144da10f0 +0x650, FUN_144eb7510) and copies the struct (kind in high dword, entity at +0x44 via FUN_140350170) into it (FUN_144b78800/786a0/78a70); 0xDE is not the waypoint task (that is 0xFC); scripts build the struct (f_4=2, f_24=2, flags 128/256) after GET_SCRIPT_TASK_STATUS(...,116); task identity u"
}
```
