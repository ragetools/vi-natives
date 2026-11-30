---
ns: SCRIPT
aliases: ["_IS_SCRIPT_SIGNAL_SET"]
confidence: rage.tools exe-ghidra-medium
---
## _HAS_SCRIPT_SIGNAL

```c
// 0x53DA7F430ADB8710
BOOL _HAS_SCRIPT_SIGNAL(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x029CC3D0",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "1429cdfc0: true when key (hash<<32|id) in the signal map has a non-empty entry list; scripts if(53DA(h,0)){act; clear}; renamed from IS_ so the block after GET_EVENT_DATA stays ascending (Has<Invoke<Peek<Post<Serialize)"
}
```
