---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_REQUEST_STATE

```c
// 0xFD77B05549D19534
int _TAG_GET_REQUEST_STATE(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467730",
 "calls": 1112,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144472c70 -> 1429ee190 -> 141fbc620 returns record +0x44; new: the writers are identified: the mode workers 142a00f00/142a0bd40 set 2 when they queue a load, 142999c70 (0xC181) sets 1, shipped _TAG_RELEASE's 14299a460 sets 5, and scripts wait for 3 (1100+ sites); so it is the tag's lifecycle state; sorts between _TAG_GET_PROP and the 0x03E9 data getter before _TAG_GET_SCENARIO_POINT"
}
```
