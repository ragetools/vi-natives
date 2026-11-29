---
ns: EVENT
confidence: rage.tools exe-behaviour+list-signature-differs
---
## ADD_SHOCKING_EVENT_FOR_ENTITY

```c
// 0x89076BDD80270C41
int ADD_SHOCKING_EVENT_FOR_ENTITY(int p0, Vector3 p1, float p2, float p3, float p4, float p5, float p6, float p7, float p8, Vector3 p9, float p10, float p11, BOOL p12, int p13, int p14);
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

## Return value

## Research
```json
{
 "rva": "0x03C04EF0",
 "calls": 156,
 "arg_cells": 17,
 "return_cells": 1,
 "evidence": "bracket ADD_OWNED_EXPLOSION..ADD_VEG_MODIFIER_SPHERE; (eventType, entity, duration and range floats..., offset vector, ...) -> handle: resolves the entity, creates the event from FUN_145cc3120(type) at entity position + offset (FUN_140872830) and returns its id (+0x10c); call sites (135, ped, 3.0, 400, 400, -1...); results go to REMOVE_SHOCKING_EVENT; AT_POSITION takes coordinates, not an entity; "
}
```
