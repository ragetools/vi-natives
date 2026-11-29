---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _ESCALATE_INCIDENT_RESPONSE

```c
// 0xC7EEFE169F131B1B
void _ESCALATE_INCIDENT_RESPONSE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E83F50",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143eb60c0: wanted incident by id (141397390, type +0x2b58==1); if force arg or vfunc+0x88 false calls 140e4f3f0(incident,2) which raises response level +0xb268 to at least 2; called after _REPORT_CRIME / TASK_ARREST_PED with _GET_WANTED_INCIDENT_FOR_PED"
}
```
